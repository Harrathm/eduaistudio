# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.8 — بنّاء لوحات المراجع (U9: Banque d'images du manuel)
================================================================================
يحوّل أي صورة من كتاب SVT الرابعة علوم تجريبية إلى « لوحة وثيقة » ثلاثية
الأبعاد بهوية EDUAI الرسمية (بنفسجي + فضي): إطار معدني بنفسجي عميق، الصورة
مضاءة ذاتياً للقراءة المثلى في Cycles CPU، شريط تعليق بخط Tajawal، شارة
رقم الصفحة، وعلامة القناة (logo-mark) في زاوية الشريط.

الاستعمال (من build.py داخل library/manuel/<chapitre>/):
    from library.plates import build_reference_plate
    plate = build_reference_plate(
        image_path="images/p012-0038-schema.jpg",
        caption="Coupe sagittale de l'appareil génital masculin",
        page=12,
    )

التوافق:
- Cycles CPU عبر --engine cycles (RDP/VM بلا GPU) — الصورة مادة مضيئة
  فتبقى مقروءة حتى بإضاءة ضعيفة.
- لا نلمس مقابض BEZIER إطلاقاً (العطب المعروف) — الإطارات المفتاحية
  تستعمل auto handles الافتراضية فقط.
- النصوص بالفرنسية فقط في المشهد 3D (العربية تعيش في manifestes JSON —
  تشكيل RTL غير موثوق في كائنات نص Blender).
"""
from __future__ import annotations

import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from eduai_materials import (  # noqa: E402
    THEME, make_emissive, make_metal, setup_camera,
    setup_three_point_lighting,
)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
FONTS_DIR = os.path.join(ROOT, "assets", "fonts", "Tajawal")
LOGO_MARK = os.path.join(ROOT, "assets", "brand", "logo-mark.png")

SOURCE_LABEL = "Manuel SVT 4\u00e8me Sciences exp\u00e9rimentales \u00b7 CNP Tunisie 2010"

# هندسة اللوحة (بالوحدات)
PLATE_W = 10.0          # عرض اللوحة الكامل
FRAME_W = 0.30          # سماكة الإطار حول الصورة
CAPTION_H = 1.05        # ارتفاع شريط التعليق
BADGE_W, BADGE_H = 1.15, 0.52
Z_IMG, Z_FRAME, Z_BACK = 0.0, -0.02, -0.55


# ------------------------------------------------------------------ عناصر

def _key(obj, attr, frame, value):
    """إطار مفتاحي آمن: قيمة + إدراج مفتاح فقط — بلا مقابض يدوية."""
    setattr(obj, attr, value)
    obj.keyframe_insert(data_path=attr, frame=frame)


def _load_font(weight="Medium"):
    path = os.path.join(FONTS_DIR, f"Tajawal-{weight}.ttf")
    return bpy.data.fonts.load(path) if os.path.exists(path) else None


def _make_text(name, body, size, font, color, location,
               align_x="CENTER", align_y="CENTER"):
    """كائن نص بخط Tajawal ومادة مضيئة بلون العلامة."""
    curve = bpy.data.curves.new(name=f"{name}_data", type="FONT")
    curve.body = body
    curve.size = size
    curve.align_x = align_x
    curve.align_y = align_y
    curve.font = font
    text = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(text)
    text.location = location
    text.data.materials.append(make_emissive(f"Mat_{name}", color, strength=2.2))
    return text


def _make_image_material(name, image_path, strength=1.0):
    """مادة مضيئة بنسيج الصورة — قراءة مثالية في Cycles CPU."""
    img = bpy.data.images.load(image_path)
    try:
        img.colorspace_settings.name = "sRGB"
    except Exception:
        pass
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    for n in list(nodes):
        nodes.remove(n)
    tex = nodes.new(type="TEX_IMAGE")
    tex.image = img
    tex.label = "Image du manuel"
    emit = nodes.new(type="EMISSION")
    emit.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    emit.inputs["Strength"].default_value = strength
    out = nodes.new(type="OUTPUT_MATERIAL")
    links.new(tex.outputs[0], emit.inputs["Color"])
    links.new(emit.outputs[0], out.inputs[0])
    return mat, img


def _make_plane(name, width, height, location, material):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=location)
    plane = bpy.context.active_object
    plane.name = name
    plane.scale = (width, height, 1.0)
    plane.data.materials.append(material)
    return plane


# ------------------------------------------------------------------ البنّاء

def build_reference_plate(
    image_path: str,
    caption: str = "",
    page: int | None = None,
    source_label: str = SOURCE_LABEL,
    plate_width: float = PLATE_W,
    emission_strength: float = 1.0,
    animate: bool = False,
    show_logo: bool = True,
):
    """لوحة وثيقة مُعهَّدة بهوية EDUAI لصورة من الكتاب المدرسي.

    :param image_path: مسار jpg الصورة (نسبي أو مطلق)
    :param caption: تعليق فرنسي قصير (شريط التعليق يُخفى إذا فارغ)
    :param page: رقم صفحة الكتاب (شارة أعلى يمين)
    :return: قاموس العناصر {frame, image, caption_bar, caption_text,
              badge, badge_text, logo, backdrop}
    """
    if not os.path.isabs(image_path):
        image_path = os.path.abspath(image_path)
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"[plates] image introuvable : {image_path}")

    mat_img, img = _make_image_material("Mat_ImageManuel", image_path,
                                        strength=emission_strength)
    iw, ih = img.size[0], img.size[1]
    inner_w = plate_width - 2 * FRAME_W
    inner_h = inner_w * ih / iw

    # ---- الإطار المعدني (فضي رفيع خلفه بنفسجي عميق)
    mat_frame = make_metal("Mat_Cadre", THEME["primaryDeep"], roughness=0.30)
    mat_edge = make_metal("Mat_Liseret", THEME["silver"], roughness=0.22)
    edge = _make_plane("Liseret", plate_width + 0.10, inner_h + 2 * FRAME_W + 0.10,
                       (0, 0, Z_FRAME - 0.005), mat_edge)
    frame = _make_plane("Cadre", plate_width, inner_h + 2 * FRAME_W,
                        (0, 0, Z_FRAME), mat_frame)

    # ---- الصورة (مضيئة ذاتياً)
    plate = _make_plane("ImageManuel", inner_w, inner_h, (0, 0, Z_IMG), mat_img)

    objects = {"frame": frame, "edge": edge, "image": plate}

    # ---- شارة رقم الصفحة (أعلى يمين الإطار)
    if page is not None:
        badge_x = plate_width / 2 - BADGE_W / 2 + 0.12
        badge_y = inner_h / 2 + FRAME_W
        mat_badge = make_emissive("Mat_Badge", THEME["primary"], strength=2.4)
        badge = _make_plane("BadgePage", BADGE_W, BADGE_H,
                            (badge_x, badge_y, Z_IMG + 0.01), mat_badge)
        badge_text = _make_text(
            "BadgeTexte", f"p.{page}", 0.34, _load_font("Bold"),
            THEME["text"], (badge_x, badge_y, Z_IMG + 0.03))
        objects["badge"] = badge
        objects["badge_text"] = badge_text

    # ---- شريط التعليق + المصدر + علامة القناة
    if caption or source_label:
        bar_y0 = -(inner_h / 2 + 2 * FRAME_W)  # حافة الإطار السفلى
        bar_cy = bar_y0 - CAPTION_H / 2
        mat_bar = make_metal("Mat_Barre", THEME["raised"], roughness=0.45)
        bar = _make_plane("BarreLegende", plate_width, CAPTION_H,
                          (0, bar_cy, Z_FRAME), mat_bar)
        objects["caption_bar"] = bar
        cy_text = bar_cy + (0.16 if (caption and source_label) else 0)
        if caption:
            objects["caption_text"] = _make_text(
                "Legende", caption, 0.40, _load_font("Medium"),
                THEME["silver"], (0, cy_text, Z_IMG + 0.01))
        if source_label:
            objects["source_text"] = _make_text(
                "Source", source_label, 0.26, _load_font("Regular"),
                THEME["secondary"], (0, bar_cy - 0.28, Z_IMG + 0.01))

        if show_logo and os.path.exists(LOGO_MARK):
            logo_w = 0.62
            # fond argenté : le logo sombre reste lisible sur la barre foncée
            mat_backing = make_metal("Mat_LogoFond", THEME["silver"],
                                     roughness=0.25)
            backing_w = logo_w + 0.16
            objects["logo_backing"] = _make_plane(
                "LogoFond", backing_w, backing_w,
                (plate_width / 2 - 0.55, bar_cy, Z_IMG + 0.008), mat_backing)
            mat_logo, _ = _make_image_material(
                "Mat_Logo", LOGO_MARK, strength=1.6)
            objects["logo"] = _make_plane(
                "LogoMarque", logo_w, logo_w,
                (plate_width / 2 - 0.55, bar_cy, Z_IMG + 0.012), mat_logo)

    # v3.8 anti-slop: خلفية التوهج خلف اللوحة حُذفت — اللوحة تقرأ بأفرانها
    # وحدودها على الكحلي الصريح، بلا هالة

    # ---- حركة الظهور (اختياري): صعود + تكبير — auto handles فقط
    if animate:
        for obj in objects.values():
            base_loc = tuple(obj.location)
            _key(obj, "location", 1,
                 (base_loc[0], base_loc[1] - 2.2, base_loc[2]))
            _key(obj, "scale", 1, (0.92, 0.92, 0.92))
            _key(obj, "location", 36, base_loc)
            _key(obj, "scale", 36, (1.0, 1.0, 1.0))

    return objects


def setup_plate_scene(objects, animate=False):
    """خلفية + كاميرا + إضاءة جاهزة للوحة (تُستدعى بعد build_reference_plate)."""
    from eduai_materials import set_world_background
    set_world_background()
    img_h = objects["image"].scale[1]
    dist = max(9.0, (img_h + CAPTION_H * 2) * 1.35)
    setup_camera(location=(0, -dist, 0), target=(0, -CAPTION_H / 2, 0),
                 focal_length=42)
    setup_three_point_lighting()
    if animate:
        bpy.context.scene.frame_start = 1
        bpy.context.scene.frame_end = 48
