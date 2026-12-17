# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.5 — مكتبة البيولوجيا الجزيئية ثلاثية الأبعاد
=====================================================================
بنّاؤون لمواضيع البيولوجيا الجزيئية (حزمة v2.5):
  - اللولب المزدوج ADN (سلسلتا سكر-فوسفات + تزاوج القواعد A=T / G≡C)
  - تصنيع البروتينات (ريبوسوم + ARNm + ARNt + سلسلة ببتيدية نامية)
  - الفعل الأنزيمي (نموذج المفتاح والقفل بثلاث حالات + دالة تحريك)

نفس عقد مكتبة U1: ناتج موحد مع دوال animate_*، بذرة ثابتة، لا نصوص
داخل 3D، والمواد من eduai_materials حصراً.

المراجع العلمية: OpenStax Biology 2e §6.5 / §14.2 / §15.5.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260502

_NT_COLORS = {"A": THEME["primary"], "U": THEME["warning"],
              "G": THEME["secondary"], "C": THEME["tertiary"]}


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


def _smooth(obj, levels=2):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


def _norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return tuple(c / l for c in v) if l else v


def _euler_from_dir(direction):
    """زوايا أويلر (XYZ) التي توجّه محور +Z للكائن نحو المتجه المعطى."""
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


def _rot_z(point, angle):
    """تدوير نقطة حول محور Z."""
    c, s = math.cos(angle), math.sin(angle)
    return (point[0] * c - point[1] * s, point[0] * s + point[1] * c, point[2])


# ---------------------------------------------------------- 1) اللولب المزدوج

def build_dna_helix(scale=1.0, base_pairs=14, turns=1.75):
    """الحمض النووي ADN — لولب مزدوج عمودي: كرات السكر-فوسفات على
    السلسلتين + درجات السلّم بروابط هيدروجينية بلونين (A=T كهرماني،
    G≡C أخضر). يعيد دالة animate_rotate(t) لتدوير اللولب حول محوره
    (تحديث المواقع والاتجاهات معاً — لا parenting مطلوب)."""
    random.seed(_SEED)
    backbone_mat = make_organic("eduai_dna_backbone", THEME["primary"],
                                roughness=0.3, subsurface=0.2)
    at_mat = make_emissive("eduai_dna_at", THEME["warning"], strength=1.5)
    gc_mat = make_emissive("eduai_dna_gc", THEME["secondary"], strength=1.5)

    r = 0.62 * scale
    rise = 0.30 * scale
    n = max(6, int(base_pairs))

    parts, names = [], []
    _tracking = []  # (obj, base_pos, base_dir أو None) لدالة التحريك

    for i in range(n):
        theta = i * (2 * math.pi * turns) / n
        z = (i - (n - 1) / 2) * rise
        ax = (r * math.cos(theta), r * math.sin(theta), z)
        bx = (-r * math.cos(theta), -r * math.sin(theta), z)

        for label, pos in (("A", ax), ("B", bx)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14,
                                                 radius=0.10 * scale, location=pos)
            o = bpy.context.active_object
            o.name = f"DNA_Backbone_{label}_{i:02d}"
            o.data.materials.append(backbone_mat)
            parts.append(o)
            names.append(f"backbone_{label.lower()}_{i:02d}")
            _tracking.append((o, pos, None))

        # درجة السلّم: نصفان بلوني الزوج (A=T كهرماني / G≡C أخضر)
        is_at = (i % 4) in (0, 1)
        mat = at_mat if is_at else gc_mat
        half = r * 0.92
        for label, direction in (("A2M", (-math.cos(theta), -math.sin(theta), 0.0)),
                                 ("M2B", (math.cos(theta), math.sin(theta), 0.0))):
            d = _norm(direction)
            center = (0.5 * half * d[0], 0.5 * half * d[1], z)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.055 * scale, depth=half,
                                                location=center,
                                                rotation=_euler_from_dir(d),
                                                vertices=12)
            rung = bpy.context.active_object
            rung.name = f"DNA_Rung_{label}_{i:02d}"
            rung.data.materials.append(mat)
            parts.append(rung)
            names.append(f"rung_{label.lower()}_{i:02d}")
            _tracking.append((rung, center, d))

    def animate_rotate(t, speed=0.5):
        """تدوير اللولب كاملاً حول محور Z — يستدعى كل إطار بمعامل t."""
        angle = float(t) * speed * 2 * math.pi
        for obj, base_pos, base_dir in _tracking:
            obj.location = _rot_z(base_pos, angle)
            if base_dir is not None:
                obj.rotation_euler = _euler_from_dir(_rot_z(base_dir, angle))

    return _register(parts, names, helpers={"animate_rotate": animate_rotate})


# ---------------------------------------------------------- 2) تصنيع البروتينات

def build_protein_synthesis(scale=1.0, codons=6):
    """تصنيع البروتينات (Traduction) — شريط ARNm نوويدي تلو نوكيدي،
    ريبوسوم بسلسلتين كبيرى وصغرى يقبل الشريط، ARNt محمّل بحمض أميني
    (رمز البدء AUG ومضاد UAC)، وسلسلة ببتيدية نامية تخرج من فوق.
    يعيد animate_translocate(t) لانزلاق الريبوسوم على الشريط."""
    random.seed(_SEED + 1)
    nt_mats = {b: make_organic(f"eduai_rna_{b}", color, roughness=0.35, subsurface=0.15)
               for b, color in _NT_COLORS.items()}
    ribo_mat = make_organic("eduai_ribosome", THEME["anatomy"], subsurface=0.35)
    trna_mat_a = make_organic("eduai_trna_a", THEME["immunity"], subsurface=0.3)
    trna_mat_b = make_organic("eduai_trna_b", THEME["tertiary"], subsurface=0.3)
    aa_mat = make_emissive("eduai_aminoacid", THEME["warning"], strength=1.6)
    chain_mat = make_organic("eduai_polypeptide", THEME["warning"],
                             roughness=0.4, subsurface=0.2)

    # تسلسل نموذجي يبدأ برمز البدء AUG
    seq = "AUGGCUACGUAUCCUGGU"
    n_codons = max(3, min(int(codons), len(seq) // 3))
    seq = seq[:n_codons * 3]

    spacing = 0.24 * scale
    codon_w = 3 * spacing
    x0 = -((n_codons - 1) * (codon_w + 0.1 * scale)) / 2

    parts, names = [], []
    movable = []  # (obj, base_pos) — يتحرك مع الريبوسوم

    # شريط ARNm
    for i, base in enumerate(seq):
        codon_i, pos_i = divmod(i, 3)
        x = x0 + codon_i * (codon_w + 0.1 * scale) + pos_i * spacing
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14,
                                             radius=0.105 * scale, location=(x, 0, 0))
        o = bpy.context.active_object
        o.name = f"mRNA_{i:02d}_{base}"
        o.data.materials.append(nt_mats[base])
        parts.append(o)
        names.append(f"mrna_{i:02d}")

    # الريبوسوم فوق الرمز الثاني (موقع ترجمة نشط)
    rib_x = x0 + 1 * (codon_w + 0.1 * scale) + spacing
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5 * scale,
                                         location=(rib_x, 0, 0.3 * scale))
    large = bpy.context.active_object
    large.name = "Ribosome_Large"
    large.scale = (1.15, 0.9, 0.62)
    large.data.materials.append(ribo_mat)
    _smooth(large)
    parts.append(large)
    names.append("ribosomeLarge")
    movable.append((large, tuple(large.location)))

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.36 * scale,
                                         location=(rib_x, 0, -0.26 * scale))
    small = bpy.context.active_object
    small.name = "Ribosome_Small"
    small.scale = (1.0, 0.8, 0.55)
    small.data.materials.append(ribo_mat)
    _smooth(small)
    parts.append(small)
    names.append("ribosomeSmall")
    movable.append((small, tuple(small.location)))

    # ARNt رسوّ على الرمز الأول (AUG) بمضاده UAC — وآخر قادم
    trna_specs = [
        ("A", trna_mat_a, x0, ("U", "A", "C")),
        ("B", trna_mat_b, x0 + codon_w + 0.1 * scale + 2 * spacing + 0.5 * scale,
         ("C", "G", "A")),
    ]
    for label, mat, x, anticodon in trna_specs:
        bpy.ops.mesh.primitive_capsule_add(radius=0.06 * scale, depth=0.5 * scale,
                                           location=(x, 0, 0.48 * scale))
        arm = bpy.context.active_object
        arm.name = f"tRNA_{label}_AnticodonArm"
        arm.data.materials.append(mat)
        _smooth(arm, levels=1)
        parts.append(arm)
        names.append(f"trna_{label.lower()}_anticodonArm")
        movable.append((arm, tuple(arm.location)))

        bpy.ops.mesh.primitive_capsule_add(radius=0.055 * scale, depth=0.4 * scale,
                                           location=(x + 0.14 * scale, 0, 0.78 * scale),
                                           rotation=(0.0, -0.5, 0.0))
        acc = bpy.context.active_object
        acc.name = f"tRNA_{label}_AcceptorArm"
        acc.data.materials.append(mat)
        _smooth(acc, levels=1)
        parts.append(acc)
        names.append(f"trna_{label.lower()}_acceptorArm")
        movable.append((acc, tuple(acc.location)))

        # مضاد الكودون: ثلاث وحدات صغيرة تحت ذراع ARNt
        for j, base in enumerate(anticodon):
            bx = x + (j - 1) * 0.11 * scale
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * scale,
                                                 location=(bx, 0, 0.16 * scale))
            nt = bpy.context.active_object
            nt.name = f"tRNA_{label}_Anti_{j}"
            nt.data.materials.append(nt_mats[base])
            parts.append(nt)
            names.append(f"trna_{label.lower()}_anti_{j}")
            movable.append((nt, tuple(nt.location)))

        # حمض أميني محمّل فوق ذراع القبول
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.085 * scale,
                                             location=(x + 0.24 * scale, 0, 0.98 * scale))
        aa = bpy.context.active_object
        aa.name = f"tRNA_{label}_AminoAcid"
        aa.data.materials.append(aa_mat)
        parts.append(aa)
        names.append(f"trna_{label.lower()}_aminoAcid")
        movable.append((aa, tuple(aa.location)))

    # السلسلة الببتيدية النامية فوق الريبوسوم
    for i in range(4):
        x = rib_x + 0.1 * scale + i * 0.13 * scale
        z = (0.92 + 0.1 * math.sin(i * 0.9)) * scale
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.105 * scale,
                                             location=(x, 0, z))
        res = bpy.context.active_object
        res.name = f"Polypeptide_{i:02d}"
        res.data.materials.append(chain_mat)
        _smooth(res, levels=1)
        parts.append(res)
        names.append(f"polypeptide_{i:02d}")
        movable.append((res, tuple(res.location)))

    def animate_translocate(t, speed=1.0):
        """انزلاق الريبوسوم (وما عليه) بمقدار t×رمز على الشريط."""
        dx = float(t) * speed * (codon_w + 0.1 * scale)
        for obj, base in movable:
            obj.location = (base[0] + dx, base[1], base[2])

    return _register(parts, names, helpers={"animate_translocate": animate_translocate})


# ---------------------------------------------------------- 3) الفعل الأنزيمي

def build_enzyme_reaction(stage="free", scale=1.0):
    """الفعل الأنزيمي (Modèle clé-serrure) — أنزيم بفصّين يحدّان الموقع
    الفعال، وركيزة ماسية الشكل. stage: free | complex | products —
    يعيّن الوضعية الابتدائية، وanimate_reaction(t) يمثّل الدورة كاملة:
    اقتراب (0-0.3) → معقد ES (0.3-0.55) → انقسام وانطلاق النواتج (0.6-1)."""
    random.seed(_SEED + 2)
    stages = ("free", "complex", "products")
    if stage not in stages:
        raise ValueError(f"stage يجب أن يكون أحد {stages} — قيمة غير صالحة: {stage!r}")

    enz_mat = make_organic("eduai_enzyme", THEME["biology"], roughness=0.4, subsurface=0.3)
    site_mat = make_emissive("eduai_active_site", THEME["danger"], strength=1.5)
    sub_mat = make_organic("eduai_substrate", THEME["warning"], subsurface=0.2)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5 * scale,
                                         location=(-0.28 * scale, 0, 0.1 * scale))
    lobe_a = bpy.context.active_object
    lobe_a.name = "Enz_LobeA"
    lobe_a.scale = (1.0, 0.9, 0.85)
    lobe_a.data.materials.append(enz_mat)
    _smooth(lobe_a)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38 * scale,
                                         location=(0.3 * scale, 0, -0.05 * scale))
    lobe_b = bpy.context.active_object
    lobe_b.name = "Enz_LobeB"
    lobe_b.scale = (0.9, 0.85, 0.8)
    lobe_b.data.materials.append(enz_mat)
    _smooth(lobe_b)

    # الموقع الفعال: جيب متوهج بين الفصين
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16 * scale,
                                         location=(0.05 * scale, 0, 0.12 * scale))
    site = bpy.context.active_object
    site.name = "Enz_ActiveSite"
    site.data.materials.append(site_mat)

    # الركيزة: شكل ماسي (متعدد وجوه) — والنواتج: نصفاها
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.19 * scale,
                                          location=(1.5 * scale, 0.4 * scale, 0.55 * scale))
    sub = bpy.context.active_object
    sub.name = "Enz_Substrate"
    sub.data.materials.append(sub_mat)

    prodA = None
    prodB = None
    for i, (sy, dx, dy, dz) in enumerate(((0.5, 1.4, 0.55, 0.45), (-0.5, 1.5, -0.5, 0.35))):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13 * scale,
                                             location=(dx * scale, dy * sy * scale,
                                                       dz * scale))
        p = bpy.context.active_object
        p.name = f"Enz_Product_{chr(65 + i)}"
        p.data.materials.append(sub_mat)
        if i == 0:
            prodA = p
        else:
            prodB = p

    parts = [lobe_a, lobe_b, site, sub, prodA, prodB]
    names = ["lobeA", "lobeB", "activeSite", "substrate", "productA", "productB"]

    site_pos = (0.05 * scale, 0, 0.18 * scale)
    sub_far = (1.5 * scale, 0.4 * scale, 0.55 * scale)
    prod_far_a = (1.4 * scale, 0.55 * scale, 0.45 * scale)
    prod_far_b = (1.5 * scale, -0.5 * scale, 0.35 * scale)

    def _set_stage(s):
        if s == "free":
            sub.location = sub_far
            sub.scale = (1.0, 1.0, 1.0)
            prodA.scale = prodB.scale = (0.0, 0.0, 0.0)
        elif s == "complex":
            sub.location = site_pos
            sub.scale = (0.85, 0.85, 0.7)
            prodA.scale = prodB.scale = (0.0, 0.0, 0.0)
        else:  # products
            sub.scale = (0.0, 0.0, 0.0)
            prodA.location = prod_far_a
            prodB.location = prod_far_b
            prodA.scale = prodB.scale = (1.0, 1.0, 1.0)

    _set_stage(stage)

    def animate_reaction(t, speed=1.0):
        """دورة التحفيز كاملة من 0 إلى 1 — يستدعى كل إطار."""
        u = max(0.0, min(float(t) * speed, 1.0))
        if u < 0.3:  # اقتراب الركيزة
            k = u / 0.3
            sub.location = tuple(sub_far[i] + (site_pos[i] - sub_far[i]) * k for i in range(3))
            sub.scale = (1.0, 1.0, 1.0)
            prodA.scale = prodB.scale = (0.0, 0.0, 0.0)
        elif u < 0.55:  # المعقد الوسيط ES
            sub.location = site_pos
            sub.scale = (0.85, 0.85, 0.7)
            prodA.scale = prodB.scale = (0.0, 0.0, 0.0)
        elif u < 0.7:  # انقسام الركيزة داخل الموقع
            k = (u - 0.55) / 0.15
            sub.scale = (1.0 - k, 1.0 - k, 1.0 - k)
            prodA.location = site_pos
            prodB.location = site_pos
            prodA.scale = prodB.scale = (k, k, k)
        else:  # انطلاق النواتج
            k = (u - 0.7) / 0.3
            sub.scale = (0.0, 0.0, 0.0)
            prodA.location = tuple(site_pos[i] + (prod_far_a[i] - site_pos[i]) * k
                                   for i in range(3))
            prodB.location = tuple(site_pos[i] + (prod_far_b[i] - site_pos[i]) * k
                                   for i in range(3))
            prodA.scale = prodB.scale = (1.0, 1.0, 1.0)

    return _register(parts, names,
                     helpers={"animate_reaction": animate_reaction, "stage": stage})
