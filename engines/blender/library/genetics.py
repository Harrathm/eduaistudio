# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.6 — مكتبة عناصر الوراثة ثلاثية الأبعاد
================================================================
بنّاء Caryotype (النمط النووي) — حزمة v2.6 (الوحدة 8):
  - 23 زوجاً من الكروموسومات المتجاسة مرتبة تنازلياً بالحجم في صفّين
  - كل كروموسوم = كروماتيدتان أختان تتصلان بالسنترومير
  - الزوج 23 الجنسي: X و Y مختلفان الحجم (أو X و X)
  - تظليل الأبوي/الأمي بمفتاحين لونيين عند show_homing=True

نفس عقد مكتبة U1: ناتج موحد {objects, center}، بذرة ثابتة، لا نصوص
داخل 3D، مواد eduai_materials حصراً.

الدرس المرجعي: الوراثة البشرية — SVT 4ème Sciences expérimentales
(تونس) — الكتاب المدرسي CNP ص 113-140.
مصادر علمية: الكتاب المدرسي CNP 2010 · OpenStax Biology 2e §13 ·
A&P 2e §29 (Chromosomes).
"""
import math

import bpy

from eduai_materials import THEME, make_emissive, make_organic

# أطوال نسبية تقريبية للأزواج 1-22 (النمط النووي القياسي)
_PAIRS = [
    (1.00, 0.48), (0.94, 0.38), (0.87, 0.46), (0.84, 0.30), (0.80, 0.46),
    (0.75, 0.40), (0.71, 0.38), (0.66, 0.28), (0.63, 0.40), (0.60, 0.34),
    (0.56, 0.36), (0.53, 0.26), (0.49, 0.30), (0.46, 0.28), (0.43, 0.36),
    (0.40, 0.32), (0.37, 0.28), (0.34, 0.42), (0.31, 0.36), (0.28, 0.32),
    (0.25, 0.36), (0.22, 0.30),
]

_X_LEN, _Y_LEN = 0.42, 0.21  # الزوج الجنسي


def _smooth(obj, levels=2):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


def _register(objs, names, helpers=None):
    out = {"objects": dict(zip(names, objs))}
    center = [0.0, 0.0, 0.0]
    n = 0
    for obj in objs:
        if obj is not None:
            for i, v in enumerate(obj.location):
                center[i] += v
            n += 1
    if n:
        center = tuple(round(c / n, 4) for c in center)
    out["center"] = center
    if helpers:
        out.update(helpers)
    return out


def build_karyotype(scale=1.0, sex="xy", show_homing=False):
    """النمط النووي (Caryotype) — 23 زوجاً في صفّين: الأزواج 1-12 في
    الأعلى و13-22 + الجنسي في الأسفل؛ الكروماتيدتان أختان لكل
    كروموسوم؛ «xy» ذكري طبيعي أو «xx» أنثوي طبيعي. عند show_homing
    يتلوّن الصبغي الأبوي كهرمانياً والأمي سماوياً (درس الطرز)."""
    if sex not in ("xy", "xx"):
        raise ValueError("sex يجب أن يكون 'xy' أو 'xx' — reçu: %r" % (sex,))

    paternal_mat = make_organic("eduai_caryo_pater", THEME["warning"], roughness=0.4)
    maternal_mat = make_organic("eduai_caryo_mater", THEME["primary"], roughness=0.4)
    neutral_mat = make_organic("eduai_caryo_neutre", THEME["immunity"], roughness=0.4)
    centro_mat = make_emissive("eduai_caryo_centro", THEME["secondary"], strength=1.6)

    parts, names = [], []
    unit = 0.52 * scale        # مسافة أفقية بين زوجين
    row_gap = 1.6 * scale      # المسافة بين الصفّين

    def _chromosome(x, y, z_row, length, label, mat):
        """كروموسوم واحد = كروماتيدتان أختان + سنترومير بينهما."""
        h = length * scale
        for copy, dy in enumerate((-0.13, 0.13)):
            bpy.ops.mesh.primitive_capsule_add(radius=0.085 * scale, depth=h,
                                               location=(x, y + dy * scale, z_row + h / 2))
            c = bpy.context.active_object
            c.name = f"Caryo_{label}_Chromatid{copy}"
            c.data.materials.append(mat)
            _smooth(c, levels=1)
            parts.append(c)
            names.append(f"{label.lower()}_chromatid{copy}")
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12,
                                             radius=0.075 * scale,
                                             location=(x, y, z_row + 0.02 * scale))
        cen = bpy.context.active_object
        cen.name = f"Caryo_{label}_Centromere"
        cen.data.materials.append(centro_mat)
        _smooth(cen, levels=1)
        parts.append(cen)
        names.append(f"{label.lower()}_centromere")

    def _pair(index, length, x, z_row):
        """زوج متجاس: صبغيان متجاوران (أبوي/أمي أو محيدان)."""
        p_mat = paternal_mat if show_homing else neutral_mat
        m_mat = maternal_mat if show_homing else neutral_mat
        _chromosome(x - 0.12 * scale, 0, z_row, length, f"P{index:02d}", p_mat)
        _chromosome(x + 0.12 * scale, 0, z_row, length, f"P{index:02d}m", m_mat)

    # الصف الأول: الأزواج 1-12
    for i, (length, _centro) in enumerate(_PAIRS[:12], start=1):
        _pair(i, length, (i - 6.5) * unit, row_gap / 2)

    # الصف الثاني: الأزواج 13-22 ثم الجنسي
    for i, (length, _centro) in enumerate(_PAIRS[12:], start=13):
        _pair(i, length, (i - 13 - 4.5) * unit, -row_gap / 2)
    sex_x = (10 - 4.5 + 1.5) * unit
    if sex == "xy":
        _chromosome(sex_x - 0.1 * scale, 0, -row_gap / 2, _X_LEN, "X",
                    neutral_mat)
        _chromosome(sex_x + 0.16 * scale, 0, -row_gap / 2, _Y_LEN, "Y",
                    neutral_mat)
    else:  # xx
        _chromosome(sex_x - 0.12 * scale, 0, -row_gap / 2, _X_LEN, "Xg",
                    neutral_mat)
        _chromosome(sex_x + 0.12 * scale, 0, -row_gap / 2, _X_LEN, "Xd",
                    neutral_mat)

    return _register(parts, names, {"sex": sex, "show_homing": show_homing})
