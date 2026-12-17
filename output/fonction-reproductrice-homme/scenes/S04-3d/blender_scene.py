# -*- coding: utf-8 -*-
"""
S04 — البنية المجسمة للخصية (Testicule) — Blender 5.3 headless
================================================================
مشهد ثلاثي الأبعاد وحيد لدرس «الوظيفة التناسلية عند الرجل» (EDUAI Motion Studio).

البنية العلمية المعروضة (مقطع أمامي مفتوح — cut-away):
  * الغلالة البيضاء (Tunica albuginea): غلاف شفاف يحيط العضو، مقصوص أمامياً.
  * الحاجز المنوي / المنصف (Mediastinum testis): شريط شاحب في الظهر تتجمع عنده الحواجز.
  * الفصيصات (Lobules): 6 فصيصات تفصلها 7 حواجز (Septula testis).
  * الأنابيب المنوية الملتفة (Tubes séminifères): لولبيات خضراء تتفرع من المنصف
    نحو المحفظة — مقطوعة عند مستوى القطع (نهايات مسدودة كما في المقطع الحقيقي).
  * النسيج البيني وخلايا لايديغ (Cellules de Leydig): كريات كهرمانية متوهجة
    نابضة ببطء داخل الحواجز بين الأنابيب.

الكاميرا: لقطة واسعة ← دوران هادئ (~28°) + تقريب بطيء (dolly-in) نحو الأنابيب.

لا نصوص داخل المشهد — التسميات تُركّب في Remotion (DiagramLabel).

التشغيل:
    blender --background --python blender_scene.py -- --output <path.mp4> --frames 0-959
    blender --background --python blender_scene.py -- --still <path.png> --frame 480 --resolution 640x360

ملاحظات توافق Blender 5.3 (انظر preview.md):
  * معرّف محرك EEVEE في 5.3 هو "BLENDER_EEVEE" لكن EEVEE ينهار هنا (لا سياق GPU:
    Intel HD 4000 / لا Vulkan) → الرندر بـ CYCLES على المعالج.
  * الـ Compositor في 5.x يستعمل scene.compositing_node_group (لا scene.node_tree).
  * ألوان THEME هي sRGB؛ تُحوّل إلى خطّي قبل إدخالها للمواد حتى يطابق الناتج
    هيكس الثيم تماماً (view_transform = Standard).
"""
import argparse
import math
import os
import random
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(_HERE)))  # .../output/<slug>/scenes/S04-3d
_BL_DIR = os.path.join(_ROOT, "engines", "blender")
sys.path.insert(0, _BL_DIR)

import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

from eduai_materials import (  # noqa: E402
    THEME, make_emissive, make_glass, make_organic, set_world_background,
    setup_camera, setup_three_point_lighting,
)
from library.organs import build_testis  # noqa: E402

# ---------------------------------------------------------------- ثوابت المشهد
FPS = 30
DURATION_S = 32.0
TOTAL_FRAMES = int(round(DURATION_S * FPS))  # 960

# أبعاد الخصية (من بنّاء build_testis: كرة نصف قطرها 1 بمقياس 0.85/0.7/1.15)
A_X, B_Y, C_Z = 0.85, 0.70, 1.15
SPINE_Y = 0.50          # المنصف (Mediastinum) عند الظهر
CUT_Y = -0.16           # مستوى القطع الأمامي (بالوحدات العالمية)
SECTORS = 6             # عدد الفصيصات
Z_LEVELS = (-0.78, -0.30, 0.18, 0.66)


# ---------------------------------------------------------------- أدوات
def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lin(color):
    """يحوّل لون الثيم (sRGB) إلى خطّي كي يخرج الرندر بنفس الهيكس."""
    return tuple(srgb_to_linear(c) for c in color)


def smoothstep(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def t_max_at(alpha: float, z: float) -> float:
    """أقصى مسافة شعاع من المنصف (0, SPINE_Y, z) باتجاه d=(sinα, -cosα, 0) داخل البيضوي."""
    sa, ca = math.sin(alpha), math.cos(alpha)
    A = (sa * sa) / (A_X * A_X) + (ca * ca) / (B_Y * B_Y)
    B = -2.0 * SPINE_Y * ca / (B_Y * B_Y)
    C = (SPINE_Y * SPINE_Y) / (B_Y * B_Y) + (z * z) / (C_Z * C_Z) - 1.0
    disc = B * B - 4.0 * A * C
    if disc <= 0.0:
        return 0.0
    return (-B + math.sqrt(disc)) / (2.0 * A)


def t_max_visible(alpha: float, z: float) -> float:
    """يقيّد الطول عند مستوى القطع الأمامي (y >= CUT_Y + هامش)."""
    t_e = t_max_at(alpha, z)
    ca = math.cos(alpha)
    if ca > 1e-4:
        t_cut = (SPINE_Y - (CUT_Y + 0.10)) / ca
        t_e = min(t_e, t_cut)
    return max(0.0, t_e)


# ---------------------------------------------------------------- بناء العضو
def cut_open(obj, plane_world_y):
    """يبتر الكائن بمستوى أفقي أمامي ويزيل الجزء الأمامي (y < plane_world_y)."""
    scale_y = obj.scale.y
    local_y = plane_world_y / scale_y
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(
        bm, geom=geom, dist=1e-5,
        plane_co=(0.0, local_y, 0.0), plane_no=(0.0, -1.0, 0.0),
        clear_inner=False, clear_outer=True,
    )
    bm.to_mesh(me)
    bm.free()
    me.update()


def add_shell_wall(obj, thickness, subsurf_levels=2):
    """يجعل القشرة جداراً له سماكة (رِيم المقطع) + تنعيم بعد السماكة."""
    for mod in list(obj.modifiers):
        if mod.type == "SUBSURF":
            obj.modifiers.remove(mod)
    solid = obj.modifiers.new("eduai_wall", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = -1.0
    solid.use_rim = True
    solid.use_rim_only = False
    sub = obj.modifiers.new("eduai_smooth", "SUBSURF")
    sub.levels = subsurf_levels
    sub.render_levels = subsurf_levels
    for poly in obj.data.polygons:
        poly.use_smooth = True


def build_interior():
    """الفصيصات والأنابيب الملتفة وخلايا لايديغ والمنصف."""
    objects = {}

    # ---------------- المنصف (Mediastinum testis) — شريط شاحب في الظهر
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.075, depth=1.85, vertices=32, location=(0.0, SPINE_Y, 0.0))
    spine = bpy.context.active_object
    spine.name = "S04_Mediastinum"
    spine_mat = make_organic("eduai_s04_mediastinum", lin(THEME["text"]),
                             roughness=0.45, subsurface=0.2)
    bsdf = next(n for n in spine_mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Emission Color"].default_value = (*lin(THEME["text"]), 1.0)
    bsdf.inputs["Emission Strength"].default_value = 0.35
    spine.data.materials.append(spine_mat)
    bev = spine.modifiers.new("bev", "BEVEL")
    bev.width = 0.02
    bev.segments = 3
    for poly in spine.data.polygons:
        poly.use_smooth = True
    objects["mediastinum"] = spine

    # ---------------- الحواجز (Septula testis) — 7 حواجز من المنصف إلى المحفظة
    septum_mat = make_organic("eduai_s04_septum", lin(THEME["text"]),
                              roughness=0.5, subsurface=0.15)
    sb = next(n for n in septum_mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    sb.inputs["Emission Color"].default_value = (*lin(THEME["primary"]), 1.0)
    sb.inputs["Emission Strength"].default_value = 0.12

    n_septa = SECTORS + 1
    for i in range(n_septa):
        alpha = math.radians(-90.0 + 180.0 * i / (n_septa - 1))
        d = Vector((math.sin(alpha), -math.cos(alpha), 0.0))
        rows = 15
        cols = 3
        verts, faces = [], []
        for r in range(rows):
            z = -C_Z * 0.95 + (2 * C_Z * 0.95) * r / (rows - 1)
            tmax = t_max_visible(alpha, z)
            if tmax <= 0.05:
                tmax = 0.05
            for c in range(cols):
                t = 0.03 + (tmax - 0.03) * (c / (cols - 1))
                p = Vector((0.0, SPINE_Y, z)) + d * t
                verts.append(p)
        for r in range(rows - 1):
            for c in range(cols - 1):
                a = r * cols + c
                faces.append((a, a + 1, a + cols + 1, a + cols))
        me = bpy.data.meshes.new(f"S04_Septum_{i:02d}")
        me.from_pydata([tuple(v) for v in verts], [], faces)
        me.update()
        ob = bpy.data.objects.new(f"S04_Septum_{i:02d}", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.data.materials.append(septum_mat)
        sol = ob.modifiers.new("thick", "SOLIDIFY")
        sol.thickness = 0.009
        sol.offset = 0.0
        objects[f"septum_{i:02d}"] = ob

    # ---------------- الأنابيب المنوية الملتفة (Tubes séminifères)
    tubule_mat = make_organic("eduai_s04_tubule", lin(THEME["biology"]),
                              roughness=0.38, subsurface=0.35)
    tb = next(n for n in tubule_mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    tb.inputs["Emission Color"].default_value = (*lin(THEME["biology"]), 1.0)
    tb.inputs["Emission Strength"].default_value = 0.22

    rnd = random.Random(20260101)
    idx = 0
    for s in range(SECTORS):
        alpha = math.radians(-90.0 + 180.0 * (s + 0.5) / SECTORS)
        d = Vector((math.sin(alpha), -math.cos(alpha), 0.0))
        for zi, z0 in enumerate(Z_LEVELS):
            z = z0 + rnd.uniform(-0.05, 0.05)
            tmax = t_max_visible(alpha, z)
            if tmax < 0.35:
                continue
            length = tmax * 0.80
            centre = Vector((0.0, SPINE_Y, z)) + d * (0.06 + length * 0.5)
            helix_r = 0.072 + 0.018 * rnd.random()
            turns = 3.2 + 2.2 * rnd.random()
            phase = rnd.uniform(0.0, math.tau)
            ob = _helix_curve(
                f"S04_Tubule_{idx:02d}", centre, d, length, helix_r, turns,
                tube_r=0.030, mat=tubule_mat, phase=phase)
            objects[f"tubule_{idx:02d}"] = ob
            idx += 1

    # ---------------- خلايا لايديغ (Cellules de Leydig) — في النسيج البيني
    leydig_mat = make_emissive("eduai_s04_leydig", lin(THEME["warning"]), strength=2.0)
    n_septa2 = SECTORS + 1
    cell = 0
    for i in range(n_septa2):
        alpha = math.radians(-90.0 + 180.0 * i / (n_septa2 - 1))
        d = Vector((math.sin(alpha), -math.cos(alpha), 0.0))
        n = Vector((-d.y, d.x, 0.0))  # عمودي على الحاجز
        for _ in range(11):
            z = rnd.uniform(-C_Z * 0.80, C_Z * 0.80)
            tmax = t_max_visible(alpha, z)
            if tmax < 0.2:
                continue
            t = rnd.uniform(0.10, tmax * 0.92)
            jitter = rnd.uniform(-0.022, 0.022)
            p = Vector((0.0, SPINE_Y, z)) + d * t + n * jitter
            p.z += rnd.uniform(-0.03, 0.03)
            r = 0.020 + 0.014 * rnd.random()
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=tuple(p))
            c = bpy.context.active_object
            c.name = f"S04_Leydig_{cell:02d}"
            c.data.materials.append(leydig_mat)
            for poly in c.data.polygons:
                poly.use_smooth = True
            objects[f"leydig_{cell:02d}"] = c
            cell += 1

    return objects, leydig_mat


def _helix_curve(name, centre, direction, length, helix_r, turns, tube_r, mat, phase=0.0):
    """لولب ملتف يمثّل أنبوباً منوياً: يبدأ وينتهي عند المنصف."""
    d = Vector(direction).normalized()
    up = Vector((0.0, 0.0, 1.0))
    u = d.cross(up).normalized()
    v = d.cross(u).normalized()

    n = max(8, int(turns * 13))
    curve = bpy.data.curves.new(f"eduai_{name}", "CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 3
    curve.bevel_depth = tube_r
    curve.bevel_resolution = 2
    curve.use_fill_caps = True
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(n)
    for i in range(n + 1):
        t = i / n
        ang = phase + math.tau * turns * t
        # تضييق عند الطرفين كي يلتصق الأنبوب بالمنصف
        taper = smoothstep(min(1.0, t / 0.10)) * smoothstep(min(1.0, (1.0 - t) / 0.10))
        rr = helix_r * (0.25 + 0.75 * taper)
        p = centre + d * (length * (t - 0.5)) + (u * math.cos(ang) + v * math.sin(ang)) * rr
        bp = spline.bezier_points[i]
        bp.co = tuple(p)
        bp.handle_left_type = "AUTO"
        bp.handle_right_type = "AUTO"
    ob = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(ob)
    ob.data.materials.append(mat)
    return ob


# ---------------------------------------------------------------- الإضاءة والرندر
def setup_lighting():
    setup_three_point_lighting(energy=(420.0, 150.0, 260.0))
    # ضوء داخلي خفيف يرفع قاع التجويف ويُظهر الأنابيب
    data = bpy.data.lights.new("EDUAI_InnerFill", type="AREA")
    data.energy = 22.0
    data.size = 1.4
    data.color = lin(THEME["primary"])
    light = bpy.data.objects.new("EDUAI_InnerFill", data)
    bpy.context.scene.collection.objects.link(light)
    light.location = (0.0, -0.75, 0.55)
    light.rotation_euler = (math.radians(58.0), 0.0, 0.0)


def setup_render(resolution, samples, engine="cycles"):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False

    scene.render.resolution_x, scene.render.resolution_y = resolution
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.fps_base = 1.0
    scene.render.film_transparent = False
    scene.render.use_motion_blur = False
    scene.render.use_persistent_data = True
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.ffmpeg.constant_rate_factor = "HIGH"
    scene.render.ffmpeg.ffmpeg_preset = "GOOD"
    scene.render.ffmpeg.gopsize = 15

    # مخرج الألوان: Standard كي تطابق ألوان الثيم الهيكس المعتمد
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    scene.view_settings.gamma = 1.0
    return scene


def setup_glare(scene):
    """توهج خفيف للمواد المضيئة (خلايا لايديغ) — Compositor 5.x."""
    try:
        ng = bpy.data.node_groups.new("EDUAI_Comp", "CompositorNodeTree")
        ng.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = ng.nodes.new("CompositorNodeRLayers")
        glare = ng.nodes.new("CompositorNodeGlare")
        glare.inputs["Type"].default_value = "Fog Glow"
        glare.inputs["Quality"].default_value = "High"
        glare.inputs["Threshold"].default_value = 1.2
        glare.inputs["Size"].default_value = 0.35
        glare.inputs["Strength"].default_value = 0.55
        out = ng.nodes.new("NodeGroupOutput")
        ng.links.new(rl.outputs["Image"], glare.inputs["Image"])
        ng.links.new(glare.outputs["Image"], out.inputs[0])
        scene.compositing_node_group = ng
        scene.render.use_compositing = True
        print("[S04] compositor glare: OK")
    except Exception as exc:  # لا نُسقط الرندر بسبب التوهج
        print(f"[S04] compositor glare: SKIPPED ({type(exc).__name__}: {exc})")


# ---------------------------------------------------------------- الحركة
def animate(scene, cam, target, group, leydig_mat, frame_start, frame_end):
    n = max(1, frame_end - frame_start)
    for f in range(frame_start, frame_end + 1, 6):
        t = (f - frame_start) / n
        u = smoothstep(t)

        az = math.radians(20.0 - 12.0 * u)
        dist = 6.15 - 4.10 * u
        h = 2.55 - 1.72 * u
        cam.location = (dist * math.sin(az), -dist * math.cos(az), h)
        cam.keyframe_insert("location", frame=f)

        target.location = (0.10 * u, 0.02 * u, 0.02 + 0.21 * u)
        target.keyframe_insert("location", frame=f)

        group.rotation_euler = (0.0, 0.0, math.radians(-7.0 + 16.0 * u))
        group.keyframe_insert("rotation_euler", frame=f)

    # نبض خلايا لايديغ (شدة الإصدار) — دورة 80 إطاراً (~2.7 ث)
    bsdf = next(n for n in leydig_mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    sock = bsdf.inputs["Emission Strength"]
    for f in range(frame_start, frame_end + 1, 8):
        phase = math.sin(2.0 * math.pi * (f - frame_start) / 80.0)
        sock.default_value = 1.7 + 0.85 * phase
        sock.keyframe_insert("default_value", frame=f)

    # تنعيم الحركة (ease in/out) على كل المنحنيات
    for ob in (cam, target, group):
        ad = ob.animation_data
        if not ad or not ad.action:
            continue
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = "AUTO_CLAMPED"
                kp.handle_right_type = "AUTO_CLAMPED"


# ---------------------------------------------------------------- CLI
def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="EDUAI S04 — testis 3D")
    p.add_argument("--output", default="//preview.mp4")
    p.add_argument("--frames", default=f"0-{TOTAL_FRAMES - 1}")
    p.add_argument("--resolution", default="960x540", help="WxH, مثال 640x360")
    p.add_argument("--samples", type=int, default=24)
    p.add_argument("--still", default="", help="مسار PNG لمعاينة إطار واحد")
    p.add_argument("--frame", type=int, default=0)
    return p.parse_args(argv)


def main():
    args = parse_args()
    frame_start, frame_end = (int(x) for x in args.frames.split("-"))
    res = tuple(int(v) for v in args.resolution.lower().split("x"))

    t0 = time.time()
    reset_scene()
    scene = bpy.context.scene

    set_world_background(color=lin(THEME["bg_deep"]), strength=1.0)
    setup_camera(location=(2.1, -5.8, 2.55), target=(0.0, 0.0, 0.02), focal_length=50)
    cam = scene.camera
    target = bpy.data.objects["EDUAI_Target"]
    setup_lighting()
    setup_render(res, args.samples)
    setup_glare(scene)

    # ---------------- العضو (أصل U7 عبر بنّاء المكتبة)
    group = bpy.data.objects.new("S04_Testis_Group", None)
    scene.collection.objects.link(group)

    asset = build_testis(with_cross_section=True, scale=1.0)
    body = asset["objects"]["body"]
    tunica = asset["objects"]["tunica"]

    # نتجاهل عناصر المقطع البدائية في البنّاء ونبني مقطعاً تشريحياً دقيقاً محلياً
    for key, ob in asset["objects"].items():
        if key in ("body", "tunica"):
            continue
        if ob is not None and ob.name in bpy.data.objects:
            bpy.data.objects.remove(ob, do_unlink=True)

    # الغلالة: زجاج شفاف أنظف (بلا ضجيج انكسار)
    tunica.data.materials.clear()
    tunica_mat = make_glass("eduai_s04_tunica", lin(THEME["text"]), roughness=0.12, ior=1.38)
    tb = next(n for n in tunica_mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    tb.inputs["Transmission Weight"].default_value = 0.72
    tb.inputs["Alpha"].default_value = 0.85
    tb.inputs["Coat Weight"].default_value = 0.4
    tunica.data.materials.append(tunica_mat)

    cut_open(body, CUT_Y)
    add_shell_wall(body, thickness=0.045, subsurf_levels=2)
    cut_open(tunica, CUT_Y)
    add_shell_wall(tunica, thickness=0.012, subsurf_levels=1)

    interior, leydig_mat = build_interior()

    # ضمّ كل شيء إلى مجموعة دوّارة واحدة
    for ob in [body, tunica] + list(interior.values()):
        ob.parent = group

    animate(scene, cam, target, group, leydig_mat, frame_start, frame_end)

    print(f"[S04] بناء المشهد: {len(bpy.data.objects)} كائن — {time.time() - t0:.1f}s")

    scene.frame_start = frame_start
    scene.frame_end = frame_end

    if args.still:
        scene.render.image_settings.file_format = "PNG"
        scene.render.filepath = args.still
        scene.frame_set(args.frame)
        t1 = time.time()
        bpy.ops.render.render(write_still=True)
        print(f"[S04] still: {args.still} ({time.time() - t1:.1f}s)")
        return

    scene.render.filepath = args.output
    t1 = time.time()
    bpy.ops.render.render(animation=True)
    print(f"[S04] رندر الفيديو: {args.output} ({time.time() - t1:.1f}s)")


if __name__ == "__main__":
    main()
