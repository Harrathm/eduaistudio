#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — قص الأشكال من صور الكتاب المدرسي (Cutout)
======================================================================
يحوّل صورة بخلفية موحدة (مخطط تشريحي من الكتاب المدرسي، رسم من
OpenStax بخلفية بيضاء...) إلى PNG شفاف جاهز للتركيب في مشاهد Remotion
أو كمرجع أصول Blender — بلا أدوات تحرير يدوية.

ماذا يفعل:
  1) إن كانت الصورة شفافة أصلاً → قص الإطار فقط
  2) وإلا → floodFill من الزوايا الأربع لإزالة الخلفية الموحدة
     (سماحية --tol قابلة للضبط) + تنعيم حافة خفيف
  3) اختيارياً --part لاستخراج أجزاء بمضلع (قطع عضو من مخطط كامل)
     مع تسجيل نقطة الارتكاز px,py في ملف JSON — لتحريك الجزء لاحقاً
     في Remotion (تدوير حول المفصل مثلاً)

الاستعمال:
    python scripts/cutout.py IMAGE.png assets NAME --tol 14
    python scripts/cutout.py page.png output/<slug>/assets heart \
        --part ventricule:520,430,60:380,300,660,320,700,600,420,640

    --part name:PX,PY,R:x1,y1,x2,y2,...   (اسم:ارتكاز:نصف قطر:مضلع)
        PX,PY = نقطة ارتكاز الجزء (مفصل/محور دوران) بإحداثيات الصورة
        R     = نصف قطر الاستبعاد حول الارتكاز من القطعة الأساسية

الناتج:
    <OUTDIR>/<NAME>.png         الشكل الكامل بقصّ الإطار
    <OUTDIR>/<NAME>_<part>.png  كل جزء (إن طلبت --part)
    <OUTDIR>/<NAME>_base.png    الباقي بعد اقتطاع الأجزاء
    <OUTDIR>/<NAME>.json        إحداثيات الإطارات ونقاط الارتكاز

يتطلب (اختياري — يقفز بتخطٍّ مهذب إن غابت):
    python -m pip install pillow opencv-python numpy

(مستوحى من cutout.py في wezz-2d-story — نفس خوارزمية floodFill
الرباعية الزوايا وآلية الأجزاء ذات الارتكاز.)
"""
import argparse
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser(description="قص الأشكال من الصور EDUAI v2.2")
    ap.add_argument("img", help="صورة المصدر (PNG/JPG بخلفية موحدة)")
    ap.add_argument("out", help="مجلد الناتج")
    ap.add_argument("name", help="اسم الأصل الناتج")
    ap.add_argument("--tol", type=int, default=14,
                    help="سماحية لون الخلفية 0-60 (14 افتراضياً)")
    ap.add_argument("--part", action="append", default=[],
                    help="name:PX,PY,R:x1,y1,x2,y2,... (قابل للتكرار)")
    args = ap.parse_args()

    try:
        import cv2
        import numpy as np
        from PIL import Image, ImageDraw, ImageFilter
    except ImportError:
        print("cutout ▸ يتطلب: python -m pip install pillow opencv-python numpy")
        print("cutout ▸ (اختياري تماماً — بقية الاستوديو لا يحتاجه)")
        sys.exit(0)

    os.makedirs(args.out, exist_ok=True)
    im = Image.open(args.img).convert("RGBA")
    A = np.array(im)

    if A[..., 3].min() > 250:
        # خلفية معتمة → إزالة بـ floodFill من الزوايا الأربع
        bgr = cv2.cvtColor(A[..., :3], cv2.COLOR_RGB2BGR)
        h, w = bgr.shape[:2]
        mask = np.zeros((h + 2, w + 2), np.uint8)
        flags = 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8) | cv2.FLOODFILL_FIXED_RANGE
        for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
            cv2.floodFill(bgr.copy(), mask, (x, y), 0,
                          (args.tol,) * 3, (args.tol,) * 3, flags)
        alpha = 255 - mask[1:-1, 1:-1]
        alpha = cv2.erode(alpha, np.ones((3, 3), np.uint8))
        alpha = cv2.GaussianBlur(alpha, (0, 0), 0.8)
        A[..., 3] = alpha

    im = Image.fromarray(A)
    meta = {}

    def save(img, key):
        bb = img.getchannel("A").point(
            lambda v: 255 if v > 8 else 0).getbbox()
        if not bb:
            return
        img.crop(bb).save(os.path.join(args.out, f"{key}.png"))
        meta[key] = {"x": bb[0], "y": bb[1],
                     "w": bb[2] - bb[0], "h": bb[3] - bb[1]}
        print(f"cutout ▸ {key}.png  {bb[2] - bb[0]}×{bb[3] - bb[1]}")

    save(im, args.name)
    claimed = Image.new("L", im.size, 0)
    for p in args.part:
        try:
            nm, pv, pts = p.split(":")
            px, py, r = map(float, pv.split(","))
            poly = list(zip(*[iter(map(float, pts.split(",")))] * 2))
        except ValueError:
            print(f"cutout ▸ تجاهل --part بصيغة خاطئة: {p[:60]}")
            continue
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon(poly, fill=255)
        m = m.filter(ImageFilter.GaussianBlur(0.7))
        piece = im.copy()
        piece.putalpha(Image.fromarray(
            (np.array(im.getchannel("A"), float)
             * np.array(m, float) / 255).astype("uint8")))
        save(piece, f"{args.name}_{nm}")
        ImageDraw.Draw(claimed).polygon(poly, fill=255)
        ImageDraw.Draw(claimed).ellipse((px - r, py - r, px + r, py + r), fill=0)
        if f"{args.name}_{nm}" in meta:
            meta[f"{args.name}_{nm}"].update(px=px, py=py)

    if args.part:
        base = im.copy()
        base.putalpha(Image.fromarray(
            (np.array(im.getchannel("A"), float)
             * (255 - np.array(claimed, float)) / 255).astype("uint8")))
        save(base, f"{args.name}_base")

    with open(os.path.join(args.out, f"{args.name}.json"), "w",
              encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    print(f"cutout ▸ البيان: {os.path.join(args.out, args.name + '.json')}")


if __name__ == "__main__":
    main()
