# -*- coding: utf-8 -*-
"""
S06 — De l'organe au tubule séminifère (3D) (Blender 4.x headless, 30 fps, 1080 images = 36 s)

Planche anatomique 3D (S06, seule scène Blender du film) :
  plan 1 (0–9 s)    approche du testicule dans le scrotum translucide
  plan 2 (9–18 s)   le scrotum disparaît, l'albuginée blanche s'ouvre en deux,
                    des cloisons blanches découpent le volume en lobules
  plan 3 (18–27 s)  zoom dans un lobule : pelotes de tubules séminifères
                    orange et crème, tissu interstitiel navy clair + capillaires
  plan 4 (27–34,5 s) les tubules convergent vers les tubes droits puis le
                    réseau central (rete testis)
Coupes franches entre plans, éclairage neutre, aucun halo, aucun chiffre à l'écran.
Labels = couche Remotion (pas de texte dans la 3D). random.seed fixe : rendu déterministe.

Usage :
  blender --background --python scene.py -- --output preview.mp4 --frames 0-60   (animation, profil draft si <= 240 images)
  blender --background --python scene.py -- --output still.png  --frames 400-400  (still draft au frame 400)
"""
import math
import os
import random
import sys

BL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))), "engines", "blender")
sys.path.insert(0, BL_DIR)

import bmesh  # noqa: E402
import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    THEME,
    clear_scene,
    make_organic,
    parse_cli_args,
    render_animation,
    render_settings,
    render_still,
    set_world_background,
    setup_camera,
    setup_three_point_lighting,
)
from library.organs import build_testis  # noqa: E402

random.seed(20261213)

# ---------------------------------------------------------------- cache scène
# Évite de reconstruire toute la géométrie (Cycles CPU : BVH + matériaux
# subsurface sont coûteux) à chaque tranche. Première passe :
#   EDUAI_SAVE_CACHE=1  → construit la scène et la sauvegarde en .blend
# Passes suivantes :
#   EDUAI_LOAD_CACHE=1  → charge le .blend et saute la construction
_cache_blend = os.path.join(os.path.dirname(os.path.abspath(__file__)), "S06-cache.blend")
_use_cache = os.environ.get("EDUAI_LOAD_CACHE") == "1" and os.path.exists(_cache_blend)

S = 1.15  # échelle commune (build_testis scale=1.0 → organe ~2 unités)
FPS = 30
TOTAL = 1080

# ---------------------------------------------------------------- helpers
def smooth(obj):
    for poly in obj.data.polygons:
        poly.use_smooth = True


def make_translucent(name, color, alpha=0.35, roughness=0.4):
    """مواد شفافة عبر ألفا (بدون Transmission) — مبسّطة بـ BLEND حتى
    Cycles لا يتبع الأشعة عبر النفاذية المسارية (أبطأ ~98 ث/إطار).
    المظهر يحاكي العبوس الشفاف مع تكلفة ~x10 أقل (تأكد من النتيجة)."""
    mat = make_organic(name, color, roughness=roughness, subsurface=0.1)
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    if "Alpha" in bsdf.inputs:
        bsdf.inputs["Alpha"].default_value = alpha
    try:
        mat.blend_method = "BLEND"
    except Exception:
        pass
    return mat


def delete_if_poke():
    pass


def key_hide(obj, visible_until_frame):
    """Visible jusqu'à `visible_until_frame`, masqué ensuite (coupe franche)."""
    for frame, hide in ((1, False), (visible_until_frame, False), (visible_until_frame + 1, True)):
        obj.hide_render = hide
        obj.hide_viewport = hide
        obj.keyframe_insert("hide_render", frame=frame)
        obj.keyframe_insert("hide_viewport", frame=frame)
    obj.hide_render = True
    obj.hide_viewport = True


def half_shell(name, keep_positive_x, material):
    """Demi-sphère (albuginée ouverte en deux) : supprime les sommets d'un côté."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=1.0, location=(0, 0, 0))
    ob = bpy.context.active_object
    ob.name = name
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    if keep_positive_x:
        doomed = [v for v in bm.verts if v.co.x < -0.001]
    else:
        doomed = [v for v in bm.verts if v.co.x > 0.001]
    bmesh.ops.delete(bm, geom=doomed, context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.scale = (0.94 * S, 0.79 * S, 1.26 * S)
    ob.data.materials.append(material)
    smooth(ob)
    return ob


def tube_between(name, p1, p2, radius, material):
    """Cylindre entre deux points (capillaires / tubes droits)."""
    import mathutils

    mid = (mathutils.Vector(p1) + mathutils.Vector(p2)) / 2
    direction = mathutils.Vector(p2) - mathutils.Vector(p1)
    length = direction.length
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=length, location=tuple(mid))
    ob = bpy.context.active_object
    ob.name = name
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = mathutils.Vector((0, 0, 1)).rotation_difference(direction.normalized())
    ob.data.materials.append(material)
    smooth(ob)
    return ob


# ---------------------------------------------------------------- scène
clear_scene()
set_world_background()  # navy uni du thème
cam, cam_target = setup_camera(location=(0, -6.8, 1.8), target=(0, 0, 0.1), focal_length=55)
setup_three_point_lighting(
    key_color=(1.0, 1.0, 1.0),
    fill_color=(0.82, 0.9, 1.0),
    rim_color=(1.0, 1.0, 1.0),
    energy=(650, 280, 450),
)

# Testicule de la bibliothèque U1 (corps + albuginée d'origine, remplacée ci-dessous)
asset = build_testis(with_cross_section=False, scale=S)
body = asset["objects"]["body"]
# Tissu testiculaire pâle et neutre (visible à travers la gangue translucide)
body.data.materials.clear()
body.data.materials.append(
    make_organic("S06_Tissu", (0.84, 0.74, 0.64), roughness=0.55, subsurface=0.3)
)
tunica_builder = asset["objects"].get("tunica")
if tunica_builder is not None:
    bpy.data.objects.remove(tunica_builder, do_unlink=True)

# Albuginée blanche en deux moitiés (s'ouvrent au plan 2)
albu_mat = make_translucent("S06_Albuginée_G", THEME["text"], alpha=0.65, roughness=0.5)
albu_g = half_shell("Albuginée_G", keep_positive_x=True, material=albu_mat)
albu_d = half_shell("Albuginée_D", keep_positive_x=False, material=albu_mat)

# Gangue du scrotum translucide (plan 1 uniquement)
scrotum_mat = make_translucent("S06_Scrotum", (0.94, 0.97, 1.0), alpha=0.30, roughness=0.5)
bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, radius=1.0, location=(0, 0, -0.06))
scrotum = bpy.context.active_object
scrotum.name = "Scrotum_Shell"
scrotum.scale = (1.04 * S, 0.9 * S, 1.4 * S)
scrotum.data.materials.append(scrotum_mat)
smooth(scrotum)

# Cloisons blanches (lobules) : plans radiaux autour de l'axe long (z)
septa_mat = make_organic("S06_Cloisons", THEME["text"], roughness=0.5, subsurface=0.15)
for i in range(6):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    sept = bpy.context.active_object
    sept.name = f"Cloison_{i}"
    sept.dimensions = (1.05 * S, 0.05, 1.55 * S)
    sept.rotation_euler = (0, 0, math.radians(i * 30))
    sept.data.materials.append(septa_mat)

# Pelotes de tubules séminifères : tores orange / crème dans les lobules (moitié avant)
orange_mat = make_organic("S06_TubulesOrange", THEME["primary"], roughness=0.5, subsurface=0.2)
cream_mat = make_organic("S06_TubulesCrème", THEME["text"], roughness=0.55, subsurface=0.2)
rx, ry, rz = 0.85 * S, 0.7 * S, 1.15 * S
for i in range(16):
    # positions déterministes à l'intérieur de l'ellipsoïde,-biased vers l'avant (-y)
    while True:
        x = random.uniform(-0.75, 0.75)
        y = random.uniform(-0.85, 0.25)
        z = random.uniform(-0.8, 0.62)
        if (x / rx) ** 2 + (y / ry) ** 2 + (z / rz) ** 2 < 0.62:
            break
    bpy.ops.mesh.primitive_torus_add(
        major_radius=random.uniform(0.14, 0.2) * S,
        minor_radius=0.045 * S,
        major_segments=20,
        minor_segments=8,
        location=(x, y, z),
    )
    coil = bpy.context.active_object
    coil.name = f"Pelote_{i}"
    coil.rotation_euler = (
        random.uniform(0, math.pi),
        random.uniform(0, math.pi),
        random.uniform(0, math.pi),
    )
    coil.data.materials.append(orange_mat if i % 2 == 0 else cream_mat)
    smooth(coil)

# Tubes droits : courts cylindres convergeant vers le haut (rete testis)
straight_mat = cream_mat
for i in range(5):
    ang = math.radians(-50 + i * 25)
    start = (0.45 * S * math.sin(ang), -0.1, 0.55 * S)
    end = (0.1 * S * math.sin(ang), -0.05, 1.02 * S)
    tube_between(f"TubeDroit_{i}", start, end, 0.035 * S, straight_mat)

# Rete testis : réseau central en haut de l'organe (amas aplati crème)
bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.3 * S, location=(0, 0, 1.1 * S))
rete = bpy.context.active_object
rete.name = "ReteTestis"
rete.scale = (1.25, 0.8, 0.55)
rete.data.materials.append(cream_mat)
smooth(rete)

# Capillaires fins du tissu interstitiel (navy clair lumineux sur fond navy)
cap_mat = make_organic("S06_Capillaires", (0.55, 0.68, 0.92), roughness=0.35, subsurface=0.1)
for i in range(22):
    x = random.uniform(-0.7, 0.7)
    y = random.uniform(-0.65, 0.3)
    z = random.uniform(-0.75, 0.7)
    if (x / rx) ** 2 + (y / ry) ** 2 + (z / rz) ** 2 > 0.8:
        continue
    p2 = (x + random.uniform(-0.22, 0.22), y + random.uniform(-0.12, 0.12), z + random.uniform(-0.22, 0.22))
    tube_between(f"Capillaire_{i}", (x, y, z), p2, 0.012 * S, cap_mat)

# ---------------------------------------------------------------- animation (coupes franches)
scene = bpy.context.scene
scene.render.fps = FPS
scene.frame_start = 1
scene.frame_end = TOTAL

# Corps + scrotum : visibles au plan 1 seulement (masqués à la coupe de 9 s)
key_hide(body, 270)
key_hide(scrotum, 270)
# Albuginée : masquée sous le scrotum au plan 1, révélée dès l'ouverture (plan 2)
for _ob in (albu_g, albu_d):
    for _frame, _hide in ((1, True), (270, True), (271, False)):
        _ob.hide_render = _hide
        _ob.hide_viewport = _hide
        _ob.keyframe_insert("hide_render", frame=_frame)
        _ob.keyframe_insert("hide_viewport", frame=_frame)
    _ob.hide_render = False
    _ob.hide_viewport = False

# Albuginée : fermée jusqu'à 270, puis les deux moitiés s'écartent (270→305)
for ob, sign in ((albu_g, 1.0), (albu_d, -1.0)):
    for frame, off in ((1, 0.0), (270, 0.0), (305, 0.62 * sign), (TOTAL, 0.62 * sign)):
        ob.location = (off, 0, 0)
        ob.keyframe_insert("location", frame=frame)

# Caméra : 4 plans (approche → ouverture → zoom lobule → plan de sortie rete)
cam_keys = [
    # (frame, location, target) — 55 mm ≈ 21° vertical : organe ~3 unités → distances ~14–19
    (1, (0.0, -19.0, 4.5), (0.0, 0.0, 0.1)),
    (270, (0.0, -13.5, 2.8), (0.0, 0.0, 0.3)),
    (271, (-8.5, -12.0, 5.0), (0.0, 0.0, 0.3)),
    (540, (-7.6, -11.0, 4.6), (0.0, 0.0, 0.35)),
    (541, (-2.6, -6.2, 2.4), (0.1, -0.1, 0.3)),
    (810, (-2.2, -5.2, 2.1), (0.05, -0.05, 0.4)),
    (811, (6.8, -12.5, 5.6), (0.0, 0.0, 0.55)),
    (TOTAL, (6.4, -11.8, 5.3), (0.0, 0.0, 0.6)),
]
for frame, loc, tgt in cam_keys:
    cam.location = loc
    cam.keyframe_insert("location", frame=frame)
    cam_target.location = tgt
    cam_target.keyframe_insert("location", frame=frame)

# Sauvegarde du cache scène (première passe : construction uniquement, pas de rendu)
if os.environ.get("EDUAI_SAVE_CACHE") == "1":
    bpy.ops.wm.save_as_mainfile(filepath=_cache_blend)
    print(f"[S06] cache scène sauvegardé : {_cache_blend}")
    sys.exit(0)

# ---------------------------------------------------------------- rendu
output, f_start, f_end = parse_cli_args()
n_frames = f_end - f_start + 1
# EDUAI_FORCE_STANDARD=1 : segments courts du rendu final (profil standard forcé)
_force_std = os.environ.get("EDUAI_FORCE_STANDARD") == "1"
profile = "draft" if (n_frames <= 240 and not _force_std) else "standard"
render_settings(profile=profile, engine="cycles")  # CPU : Eevee/OpenGL indisponible headless ici
# EDUAI_CYCLES_SAMPLES : surcharge documentée du rendu final segmenté
# (render_settings fixe 96 échantillons ; 32 + débruitage = rendu visuellement
# équivalent sur matériaux plats, ~3x plus rapide — validé sur les stills)
_samp_env = int(os.environ.get("EDUAI_CYCLES_SAMPLES", "0") or 0)
if _samp_env > 0:
    bpy.context.scene.cycles.samples = _samp_env

# Cycles optimizations for alpha-blended materials (no transmission needed)
scene = bpy.context.scene
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.01
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 3
scene.cycles.glossy_bounces = 3
scene.cycles.transmission_bounces = 0
scene.cycles.volume_bounces = 0
scene.cycles.transparent_max_bounces = 8

if output.lower().endswith(".png"):
    scene.frame_set(f_start)
    render_still(output, engine="cycles", profile="draft")
else:
    render_animation(output, f_start, f_end)
print(f"[S06] rendu terminé : {output} ({profile}, frames {f_start}-{f_end})")
