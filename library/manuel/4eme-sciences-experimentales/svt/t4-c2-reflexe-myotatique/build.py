# -*- coding: utf-8 -*-
"""U9 — لوحات مراجع الكتاب المدرسي: Étude d'une réaction motrice : le réflexe myotatique

يحوّل أي صورة من صور هذا الفصل إلى « لوحة وثيقة » بهوية EDUAI
(إطار بنفسجي + شريط تعليق + شارة الصفحة) جاهزة للرندر في Cycles CPU.

الاستعمال:
    blender --background --python build.py -- --list              # قائمة الصور
    blender --background --python build.py -- --preview           # أول صورة
    blender --background --python build.py -- --image <id> --preview
    blender --background --python build.py -- --image <id> --preview --engine cycles
    blender --background --python build.py -- --image <id> --animate --preview
"""
import argparse
import json
import os
import sys
from pathlib import Path

import bpy


def studio_root():
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "plates.py").exists():
            return p
    raise SystemExit("[eduai] جذر الاستوديو غير موجود")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import render_still  # noqa: E402
from library.plates import build_reference_plate, setup_plate_scene  # noqa: E402

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE / "images.json").read_text(encoding="utf-8"))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true",
                        help="عرض كل صور الفصل")
    parser.add_argument("--image", default=None,
                        help="معرّف الصورة (أو رقمها التسلسلي) — الافتراضي: الأولى")
    parser.add_argument("--animate", action="store_true",
                        help="حركة ظهور (48 إطاراً)")
    parser.add_argument("--preview", action="store_true",
                        help="رندر معاينة PNG")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"))
    parser.add_argument("--res", type=int, default=100,
                        help="مقياس دقة المعاينة بالمئة")
    args = parser.parse_args(argv)

    images = MANIFEST["images"]
    if args.list:
        print(f"{MANIFEST['count']} صورة — {MANIFEST['chapter']}")
        for i, img in enumerate(images, 1):
            print(f"  {i:3d}. {img['id']:26} p.{img['page']:<3} "
                  f"{img['type']:12} {img['desc']['fr']}")
        return

    if args.image is None:
        img = images[0]
    else:
        img = next((x for x in images if x["id"] == args.image), None)
        if img is None and args.image.isdigit():
            idx = int(args.image) - 1
            img = images[idx] if 0 <= idx < len(images) else None
        if img is None:
            raise SystemExit(f"[eduai] صورة غير موجودة: {args.image} — "
                             f"استعمل --list")

    objects = build_reference_plate(
        image_path=str(HERE / img["file"]),
        caption=img["desc"]["fr"],
        page=img["page"],
        animate=args.animate,
    )
    setup_plate_scene(objects, animate=args.animate)

    blend = HERE / f"{img['id']}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))
    print(f"[eduai] لوحة: {img['id']} (p.{img['page']}) — "
          f"{len(objects)} عنصراً، محفوظة في {blend.name}")

    if args.preview:
        render_still(HERE / f"{img['id']}-preview.png",
                     engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
