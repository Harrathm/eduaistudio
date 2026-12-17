# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 1: مكتبة الخلايا والأنسجة ثلاثية الأبعاد
======================================================================
بنّاؤون للخلايا (نطفة، بويضة، خلية جسمية بعضياتها، عصبون) وللأنسجة
(نسيج طلائي مبطن، نسيج غدي)، ومنذ v2.5 عضيات البلاستيدة الخضراء
(التصنيع الضوئي). نفس عقد مكتبة الأعضاء: ناتج موحد، بذرة عشوائية
ثابتة، لا نصوص داخل 3D.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260102


def _norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return tuple(c / l for c in v) if l else v


def _euler_from_dir(direction):
    """زوايا أويلر (XYZ) التي توجّه محور +Z للكائن نحو المتجه المعطى."""
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


def _register(objs, names):
    objects = {}
    center = [0.0, 0.0, 0.0]
    n = 0
    for name, obj in zip(names, objs):
        objects[name] = obj
        if obj is not None:
            for i, v in enumerate(obj.location):
                center[i] += v
            n += 1
    if n:
        center = tuple(round(c / n, 4) for c in center)
    return {"objects": objects, "center": center}


def _smooth(obj, levels=2):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


def build_spermatozoon(scale=1.0, flagellum_segments=14):
    """النطفة (Spermatozoïde) — رأس بيضوي مفلطح + قطعة وسطى بالنُّبيبات
    + سوط مقسم الحركات (تُحرَّك في المشهد بموجة جيبية عبر keyframes).

    قطع السوط أجزاء مستقلة باسم flagellum_00..N لتسهيل تحريك الموجة.
    """
    random.seed(_SEED)
    head_mat = make_organic("eduai_sperm_head", THEME["genetics"], roughness=0.25, subsurface=0.15)
    mid_mat = make_emissive("eduai_sperm_midpiece", THEME["biology"], strength=2.2)
    tail_mat = make_glass("eduai_sperm_tail", THEME["primary"], ior=1.35)

    # الرأس: كرة مفلطحة (5×3 ميكرومتر إجرائياً)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.5 * scale,
                                         location=(0, 0, 0))
    head = bpy.context.active_object
    head.name = "Sperm_Head"
    head.scale = (1.0, 0.62, 0.8)
    head.data.materials.append(head_mat)
    _smooth(head)

    # الأكروزوم: قشرة أمامية زجاجية
    acro = head.copy()
    acro.data = head.data.copy()
    acro.name = "Sperm_Acrosome"
    acro.scale = (0.8, 0.5, 0.65)
    acro.location = (0.18 * scale, 0, 0)
    acro.data.materials.append(make_glass("eduai_sperm_acrosome", THEME["text"], ior=1.4))
    bpy.context.scene.collection.objects.link(acro)

    # القطعة الوسطى (Mitochondries): أسطوانة متوهجة
    bpy.ops.mesh.primitive_cylinder_add(radius=0.11 * scale, depth=0.55 * scale,
                                        location=(-0.62 * scale, 0, 0),
                                        rotation=(0, math.pi / 2, 0))
    mid = bpy.context.active_object
    mid.name = "Sperm_Midpiece"
    mid.data.materials.append(mid_mat)
    _smooth(mid, levels=1)

    # السوط: سلسلة أسطوانات رفيعة تتناقص
    parts = [head, acro, mid]
    names = ["head", "acrosome", "midpiece"]
    x = -0.95 * scale
    for i in range(flagellum_segments):
        seg_r = (0.09 - 0.005 * i) * scale
        bpy.ops.mesh.primitive_cylinder_add(radius=max(seg_r, 0.02 * scale),
                                            depth=0.34 * scale,
                                            location=(x, 0, 0),
                                            rotation=(0, math.pi / 2, 0))
        seg = bpy.context.active_object
        seg.name = f"Sperm_Flagellum_{i:02d}"
        seg.data.materials.append(tail_mat)
        parts.append(seg)
        names.append(f"flagellum_{i:02d}")
        x -= 0.33 * scale

    return _register(parts, names)


def build_ovum(scale=1.0):
    """البويضة (Ovule) — خلية كروية كبيرة بغشاء شفاف وتاج الخلايا
    التاجية (Corona radiata). للدرس الموازي والتصور المقارن."""
    random.seed(_SEED + 1)
    cyto = make_glass("eduai_ovum_cytoplasm", THEME["biology"], ior=1.36)
    zone = make_glass("eduai_ovum_zona", THEME["tertiary"], ior=1.40)
    corona = make_organic("eduai_ovum_corona", THEME["anatomy"], roughness=0.7)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    cell = bpy.context.active_object
    cell.name = "Ovum_Cell"
    cell.data.materials.append(cyto)
    _smooth(cell)

    zona = cell.copy()
    zona.data = cell.data.copy()
    zona.name = "Ovum_ZonaPellucida"
    zona.scale = (1.12, 1.12, 1.12)
    zona.data.materials.append(zone)
    bpy.context.scene.collection.objects.link(zona)

    # خلايا تاجية: كرات صغيرة موزعة على نصف الكرة الخارجي
    parts = [cell, zona]
    names = ["cell", "zonaPellucida"]
    for i in range(16):
        angle = i * (2 * math.pi / 16)
        tilt = 0.45 + 0.1 * math.sin(3 * angle)
        loc = (1.35 * math.cos(tilt) * math.cos(angle),
               1.35 * math.cos(tilt) * math.sin(angle),
               1.35 * math.sin(tilt))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.14 * scale,
                                             location=tuple(c * scale for c in loc))
        c = bpy.context.active_object
        c.name = f"Ovum_Corona_{i:02d}"
        c.data.materials.append(corona)
        _smooth(c, levels=1)
        parts.append(c)
        names.append(f"corona_{i:02d}")

    return _register(parts, names)


def build_somatic_cell(scale=1.0, organelle_count=9):
    """خلية جسمية بعضياتها: غشاء، نواة متوهجة، متقدرات، شبكة إندوبلازمية،
    جسم غولجي، ليساتات — الخيار الافتراضي لأي درس خلوي عام."""
    random.seed(_SEED + 2)
    membrane = make_glass("eduai_cell_membrane", THEME["primary"], ior=1.35)
    cyto = make_organic("eduai_cell_cytoplasm", THEME["surface"], roughness=0.6, subsurface=0.5)
    nucleus = make_emissive("eduai_cell_nucleus", THEME["genetics"], strength=2.0)
    mito = make_emissive("eduai_cell_mito", THEME["biology"], strength=1.4)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    cell = bpy.context.active_object
    cell.name = "Cell_Membrane"
    cell.scale = (1.0, 0.82, 0.9)
    cell.data.materials.append(membrane)
    _smooth(cell)

    inner = cell.copy()
    inner.data = cell.data.copy()
    inner.name = "Cell_Cytoplasm"
    inner.scale = (0.92, 0.74, 0.82)
    inner.data.materials.append(cyto)
    bpy.context.scene.collection.objects.link(inner)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.34 * scale, location=(0.18 * scale, -0.1, 0.05))
    nuc = bpy.context.active_object
    nuc.name = "Cell_Nucleus"
    nuc.data.materials.append(nucleus)
    _smooth(nuc, levels=1)

    parts = [cell, inner, nuc]
    names = ["membrane", "cytoplasm", "nucleus"]

    # متقدرات: كبسولات موزعة دائرياً حول النواة
    for i in range(organelle_count):
        angle = i * (2 * math.pi / organelle_count)
        r = 0.62 * scale
        if i % 3 == 0:  # كل ثالث عنصر: جسم غولجي (أقراص)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.09 * scale, depth=0.05 * scale,
                                                location=(r * math.cos(angle),
                                                          r * math.sin(angle),
                                                          0.3 * scale),
                                                rotation=(math.pi / 3, angle, 0))
            g = bpy.context.active_object
            g.name = f"Cell_Golgi_{i:02d}"
            g.data.materials.append(make_organic(f"eduai_golgi_{i}", THEME["warning"]))
            _smooth(g, levels=1)
            parts.append(g); names.append(f"golgi_{i:02d}")
        else:  # متقدرة
            bpy.ops.mesh.primitive_capsule_add(radius=0.07 * scale, depth=0.2 * scale,
                                               location=(r * math.cos(angle),
                                                         r * math.sin(angle),
                                                         (0.25 if i % 2 else -0.2) * scale),
                                               rotation=(angle, math.pi / 4, 0))
            m = bpy.context.active_object
            m.name = f"Cell_Mito_{i:02d}"
            m.data.materials.append(mito)
            parts.append(m); names.append(f"mito_{i:02d}")

    return _register(parts, names)


def build_neuron(scale=1.0):
    """العصبون (Neurone) — جسم الخلية + تغصنات + محور أسطواني بغمد
    مياليني مقسم — لدروس التواصل العصبي."""
    random.seed(_SEED + 3)
    body_mat = make_organic("eduai_neuron_body", THEME["tertiary"], subsurface=0.4)
    myelin = make_emissive("eduai_neuron_myelin", THEME["primary"], strength=1.5)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45 * scale, location=(0, 0, 0))
    soma = bpy.context.active_object
    soma.name = "Neuron_Soma"
    soma.data.materials.append(body_mat)
    _smooth(soma)

    parts = [soma]
    names = ["soma"]

    # التغصنات: مخاريط رفيعة متفرعة
    for i, (angle, lift) in enumerate([(0.6, 0.5), (1.5, 0.15), (2.4, 0.5),
                                       (3.4, 0.15), (4.3, 0.5), (5.3, 0.15)]):
        bpy.ops.mesh.primitive_cone_add(radius1=0.05 * scale, radius2=0.012 * scale,
                                        depth=0.75 * scale,
                                        location=(-0.45 * scale * math.cos(angle),
                                                  0.45 * scale * math.sin(angle),
                                                  lift * scale),
                                        rotation=(math.pi / 2.5 * math.sin(angle),
                                                  math.pi / 2 - angle, 0))
        d = bpy.context.active_object
        d.name = f"Neuron_Dendrite_{i}"
        d.data.materials.append(body_mat)
        parts.append(d); names.append(f"dendrite_{i}")

    # المحور + غمد مياليني (فقرات)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07 * scale, depth=2.2 * scale,
                                        location=(1.5 * scale, 0, 0),
                                        rotation=(0, math.pi / 2, 0))
    axon = bpy.context.active_object
    axon.name = "Neuron_Axon"
    axon.data.materials.append(body_mat)
    parts.append(axon); names.append("axon")

    for i in range(6):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.13 * scale, depth=0.22 * scale,
                                            location=((0.75 + i * 0.34) * scale, 0, 0),
                                            rotation=(0, math.pi / 2, 0))
        node = bpy.context.active_object
        node.name = f"Neuron_Myelin_{i:02d}"
        node.data.materials.append(myelin)
        parts.append(node); names.append(f"myelin_{i:02d}")

    # زر محوري
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12 * scale, location=(2.68 * scale, 0, 0))
    terminal = bpy.context.active_object
    terminal.name = "Neuron_Terminal"
    terminal.data.materials.append(make_emissive("eduai_neuron_terminal", THEME["warning"], 2.5))
    parts.append(terminal); names.append("terminal")

    return _register(parts, names)


# ------------------------------------------------- v2.5: البلاستيدة الخضراء

def build_chloroplast(scale=1.0, grana_count=4):
    """البلاستيدة الخضراء (Chloroplaste) — محفظة زجاجية مفلطحة على شكل
    عدسة، في ستروماها أكوام جرانا من أقراص ثايلاكويدية متوهجة تصلها
    صفيحات، مع حبيبة نشا وDNA حلقي وريبوسومات. للدروس التصنيع الضوئي."""
    random.seed(_SEED + 5)
    outer_mat = make_glass("eduai_chloro_outer", THEME["biology"], ior=1.38)
    inner_mat = make_glass("eduai_chloro_inner", THEME["secondary"], ior=1.40)
    thyla_mat = make_emissive("eduai_chloro_thylakoid", THEME["biology"], strength=1.8)
    lamella_mat = make_glass("eduai_chloro_lamella", THEME["primary"], ior=1.36)
    starch_mat = make_organic("eduai_chloro_starch", THEME["text"], subsurface=0.4)
    dna_mat = make_emissive("eduai_chloro_dna", THEME["genetics"], strength=2.2)
    ribo_mat = make_emissive("eduai_chloro_ribo", THEME["warning"], strength=1.2)

    # المحفظتان: عدسة مزدوجة الغشاء
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    outer = bpy.context.active_object
    outer.name = "Chloroplast_Outer"
    outer.scale = (1.3, 0.78, 0.55)
    outer.data.materials.append(outer_mat)
    _smooth(outer)

    inner = outer.copy()
    inner.data = outer.data.copy()
    inner.name = "Chloroplast_Inner"
    inner.scale = (1.22, 0.7, 0.48)
    inner.data.materials.append(inner_mat)
    bpy.context.scene.collection.objects.link(inner)

    parts, names = [outer, inner], ["outer", "inner"]

    # الجرانا: أكوام أقراص ثايلاكويدية
    grana_pos = [(0.45, 0.18, 0.08), (-0.4, -0.1, 0.1),
                 (0.05, -0.28, -0.06), (-0.15, 0.3, -0.1)][:max(2, int(grana_count))]
    tops = []
    for g, (x, y, z) in enumerate(grana_pos):
        for d in range(5):
            bpy.ops.mesh.primitive_cylinder_add(radius=0.17 * scale, depth=0.04 * scale,
                                                location=((x) * scale, (y) * scale,
                                                          (z + d * 0.06) * scale),
                                                vertices=24)
            disc = bpy.context.active_object
            disc.name = f"Granum_{g:02d}_Disc_{d}"
            disc.data.materials.append(thyla_mat)
            parts.append(disc)
            names.append(f"granum_{g:02d}_disc_{d}")
        tops.append(((x) * scale, (y) * scale, (z + 4 * 0.06) * scale))

    # صفيحات سترومية تصل قمم الجرانا
    for i in range(len(tops) - 1):
        a, b = tops[i], tops[i + 1]
        d = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
        length = math.sqrt(sum(c * c for c in d))
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.022 * scale, depth=length,
                                            location=mid, rotation=_euler_from_dir(d))
        lam = bpy.context.active_object
        lam.name = f"Chloroplast_Lamella_{i:02d}"
        lam.data.materials.append(lamella_mat)
        parts.append(lam)
        names.append(f"lamella_{i:02d}")

    # حبيبتا نشا + DNA حلقي + ريبوسومات
    for i, (x, y, z, r) in enumerate([(0.3, -0.25, 0.1, 0.14), (-0.28, 0.22, -0.12, 0.11)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * scale,
                                             location=(x * scale, y * scale, z * scale))
        st = bpy.context.active_object
        st.name = f"Chloroplast_Starch_{i:02d}"
        st.data.materials.append(starch_mat)
        _smooth(st, levels=1)
        parts.append(st)
        names.append(f"starch_{i:02d}")

    bpy.ops.mesh.primitive_torus_add(location=(0.2 * scale, -0.12 * scale, 0.05 * scale),
                                     rotation=(0.5, 0.4, 0.0),
                                     major_radius=0.08 * scale, minor_radius=0.014 * scale)
    dna = bpy.context.active_object
    dna.name = "Chloroplast_DNA"
    dna.data.materials.append(dna_mat)
    parts.append(dna)
    names.append("dna")

    for i, (x, y, z) in enumerate([(-0.05, 0.15, 0.15), (0.12, 0.3, -0.08)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.035 * scale,
                                             location=(x * scale, y * scale, z * scale))
        rb = bpy.context.active_object
        rb.name = f"Chloroplast_Ribosome_{i:02d}"
        rb.data.materials.append(ribo_mat)
        parts.append(rb)
        names.append(f"ribosome_{i:02d}")

    return _register(parts, names)


def build_epithelium_tissue(rows=4, cols=8, scale=1.0):
    """نسيج طلائي مبطن (Epithélium) — شبكة خلايا مسدسة الشكل تقريباً
    على صفيحة قاعدية — لدروس الأنسجة والغدد."""
    random.seed(_SEED + 4)
    cell_mat = make_organic("eduai_epithelium_cell", THEME["biology"], subsurface=0.3)
    basal = make_glass("eduai_epithelium_basal", THEME["primary"])

    parts, names = [], []
    for r in range(rows):
        offset = 0.5 if r % 2 else 0.0
        for c in range(cols):
            x = (c + offset) * 0.52 * scale
            z = r * 0.42 * scale
            bpy.ops.mesh.primitive_cylinder_add(radius=0.27 * scale, depth=0.38 * scale,
                                                location=(x, 0, z), vertices=6)
            cell = bpy.context.active_object
            cell.name = f"Epithelium_Cell_{r:02d}_{c:02d}"
            cell.data.materials.append(cell_mat)
            cell.scale = (1.0, 1.0, 0.62 + 0.05 * ((r + c) % 3))
            _smooth(cell, levels=1)
            parts.append(cell)
            names.append(f"cell_{r:02d}_{c:02d}")

    # الصفيحة القاعدية
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=((cols - 1) * 0.26 * scale, 0,
                                                        -0.28 * scale))
    plate = bpy.context.active_object
    plate.name = "Epithelium_BasalPlate"
    plate.scale = (cols * 0.28 * scale, 0.22 * scale, 0.05 * scale)
    plate.data.materials.append(basal)
    parts.append(plate); names.append("basalPlate")

    return _register(parts, names)
