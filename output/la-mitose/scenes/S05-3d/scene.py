# -*- coding: utf-8 -*-
"""
S05 — Chromosome répliqué en X (Blender 4.x, headless)
======================================================
Leçon : la-mitose (SVT 4ème Sciences expérimentales, Tunisie) — FR.
Durée : 37,5 s @ 30 fps = 1125 images.

CONTENU SCIENTIFIQUE (storyboard S05, approuvé)
  - Deux chromatides sœurs identiques (THEME["genetics"]) incurvées, réunies
    au centromère → la structure en X observée au microscope.
  - Centromère au centre, couleur secondaire (THEME["secondary"]) + pouls léger :
    c'est l'élément le plus lisible colorimétriquement.
  - Deux plaques kinétochores (points d'accroche) et le faisceau de fibres du
    fuseau mitotique venant des deux pôles : elles sépareront plus tard les
    chromatides sœurs vers les deux pôles de la cellule.
  - Aucun texte dans le 3D : la couche Remotion ajoute la légende.

GEOMETRIE
  Tube maillé (loft) le long d'une courbe paramétrique — pas de modèle externe,
  que des primitives bpy + un maillage généré. Chromatides effilées aux
  extrémités, étranglées au centromère, avec une ondulation discrète évoquant
  l'enroulement de la chromatine.

CAMERA
  Turntable de 130° (rig parenté) + dolly-in doux vers le centromère,
  interpolation BEZIER (AUTO_CLAMPED) — aucune saccade.

MOTEUR
  EEVEE par défaut ; `--engine cycles` (ou EDUAI_ENGINE=cycles) = CPU, sûr en
  RDP/VM sans OpenGL.

Exécution :
    blender --background --python output/la-mitose/scenes/S05-3d/scene.py -- \
        --output output/la-mitose/render/scenes/S05.mp4 --frames 0-1125
    ... --engine cycles --res 50          # aperçu CPU
    ... --still apercu.png --still-frame 1000
"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

_HERE = os.path.dirname(os.path.abspath(__file__))          # …/scenes/S05-3d


def _studio_root():
    """Remonte jusqu'à la racine du studio (robuste au déplacement du fichier)."""
    here = _HERE
    for _ in range(8):
        if os.path.isfile(os.path.join(here, "engines", "blender", "library", "organs.py")):
            return here
        here = os.path.dirname(here)
    raise SystemExit("[S05] racine du studio introuvable depuis " + _HERE)


BL_DIR = os.path.join(_studio_root(), "engines", "blender")
sys.path.insert(0, BL_DIR)

from eduai_materials import (  # noqa: E402
    THEME, clear_scene, make_emissive, make_organic,
    render_animation, render_settings, render_still,
    set_world_background, setup_camera, setup_three_point_lighting,
)

random.seed(5190)  # reproductibilité stricte entre deux rendus

FPS = 30

# ------------------------------------------------------------------ proportions
BEND_X = 0.082      # écartement des deux coudes au centromère (2 chromatides visibles)
TIP_X = 0.600       # écartement des extrémités (ouverture du X)
TIP_Z = 1.020       # demi-hauteur du X
BASE_R = 0.070      # rayon du corps de la chromatide
Y_SPLAY = 0.140     # profondeur des extrémités (les deux chromatides se croisent en 3D)

CENTRO_SCALE = (0.145, 0.114, 0.104)   # ellipsoïde du centromère
PLATE_X = 0.176                        # plaques kinétochores
POLE_X = 2.550                         # pôles du fuseau


# ------------------------------------------------------------------ utilitaires
def _smooth(obj):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    return obj


def _tint_emission(mat, color, strength):
    """Auto-éclairage très faible : garde la teinte du thème fidèle sous les
    lumières violettes du studio (sans délavorer la matière)."""
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    if "Emission Color" in bsdf.inputs:          # Blender 4.x
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
    bsdf.inputs["Emission Strength"].default_value = strength
    return mat


def _mesh_object(name, verts, faces, mat):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(mat)
    _smooth(obj)

    # normales cohérentes (le maillage est généré, l'ordre des faces est déduit)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    obj.select_set(False)
    return obj


def _tube(name, path_fn, radius_fn, mat, samples=170, ring=18):
    """Tube plein le long d'une courbe paramétrique (u ∈ [0, 1])."""
    pts = [Vector(path_fn(i / (samples - 1.0))) for i in range(samples)]
    verts, faces = [], []
    up_ref = Vector((0.0, 1.0, 0.0))

    for i, p in enumerate(pts):
        if i == 0:
            tang = pts[1] - pts[0]
        elif i == samples - 1:
            tang = pts[-1] - pts[-2]
        else:
            tang = pts[i + 1] - pts[i - 1]
        tang.normalize()
        ref = up_ref if abs(tang.dot(up_ref)) < 0.95 else Vector((1.0, 0.0, 0.0))
        n1 = tang.cross(ref).normalized()
        n2 = tang.cross(n1).normalized()
        r = max(radius_fn(i / (samples - 1.0)), 0.0035)
        for k in range(ring):
            a = math.tau * k / ring
            verts.append(p + n1 * (r * math.cos(a)) + n2 * (r * math.sin(a)))

    for i in range(samples - 1):
        for k in range(ring):
            a0 = i * ring + k
            a1 = i * ring + (k + 1) % ring
            b0 = (i + 1) * ring + k
            b1 = (i + 1) * ring + (k + 1) % ring
            faces.append((a0, a1, b1, b0))

    # bouchons (rayon quasi nul aux extrémités → extrémités arrondies)
    tip_a = len(verts)
    verts.append(pts[0])
    tip_b = len(verts)
    verts.append(pts[-1])
    last = (samples - 1) * ring
    for k in range(ring):
        faces.append((tip_a, (k + 1) % ring, k))
        faces.append((tip_b, last + k, last + (k + 1) % ring))

    return _mesh_object(name, verts, faces, mat)


def _ellipsoid(name, location, scale, mat, segments=32, rings=18):
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=1.0, location=location, segments=segments, ring_count=rings)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return _smooth(obj)


def _fiber(name, p0, p1, radius, mat):
    d = Vector(p1) - Vector(p0)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=radius, depth=d.length, vertices=14,
        location=tuple(Vector(p0) + d * 0.5))
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = d.to_track_quat("Z", "Y")
    obj.data.materials.append(mat)
    return _smooth(obj)


def _key(obj, attr, frame, value):
    setattr(obj, attr, value)
    obj.keyframe_insert(data_path=attr, frame=frame)


def _bezier(obj):
    """Interpolation BEZIER lissée (AUTO_CLAMPED) sur toutes les courbes."""
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"


# ------------------------------------------------------------------ chromatide
def _chromatid_path(sign, y_sign):
    """Courbe du corps d'une chromatide : coude au centromère, extrémités
    ouvertes (la moitié d'un X), léger décalage en profondeur."""
    def path(u):
        s = 2.0 * u - 1.0
        a = abs(s)
        x = sign * (BEND_X + (TIP_X - BEND_X) * a ** 1.15)
        z = TIP_Z * s
        y = y_sign * Y_SPLAY * a ** 1.6
        return (x, y, z)
    return path


def _chromatid_radius(u):
    s = 2.0 * u - 1.0
    a = abs(s)
    r = BASE_R
    r *= 1.0 - 0.28 * a ** 2.4                              # effilement
    r *= 1.0 - 0.34 * math.exp(-(s / 0.20) ** 2)            # étranglement centromérique
    r *= 1.0 + 0.050 * math.sin(math.tau * 11.0 * u)        # enroulement chromatine
    edge = max(0.0, (a - 0.94) / 0.06)                      # arrondi des extrémités
    r *= math.sqrt(max(0.0, 1.0 - min(1.0, edge) ** 2))
    return max(r, 0.0035)


# ------------------------------------------------------------------ construction
def build_chromosome():
    """Chromosome répliqué : 2 chromatides sœurs + centromère + kinétochores."""
    chrom_mat = make_organic("Mat_Chromatide", THEME["genetics"],
                             roughness=0.34, subsurface=0.10)
    _tint_emission(chrom_mat, THEME["genetics"], 0.22)
    centro_mat = make_emissive("Mat_Centromere", THEME["secondary"], strength=0.90)
    plate_mat = make_emissive("Mat_Kinetochore", THEME["secondary"], strength=0.70)

    parts = {}

    # 1) les deux chromatides sœurs (même matériau : elles sont identiques)
    for tag, sign, y_sign in (("A", -1.0, -1.0), ("B", 1.0, 1.0)):
        parts[f"chromatide_{tag}"] = _tube(
            f"Chromatide_{tag}",
            _chromatid_path(sign, y_sign),
            _chromatid_radius,
            chrom_mat,
        )

    # 2) centromère : ellipsoïde qui réunit les deux coudes + pouls
    core = _ellipsoid("Centromere", (0, 0, 0), CENTRO_SCALE, centro_mat)
    parts["centromere"] = core

    # 3) plaques kinétochores : faces d'accroche tournées vers chaque pôle
    for tag, side in (("G", -1.0), ("D", 1.0)):
        parts[f"kinetochore_{tag}"] = _ellipsoid(
            f"Kinetochore_{tag}",
            (side * PLATE_X, 0, 0),
            (0.030, 0.058, 0.058),
            plate_mat,
            segments=24, rings=14,
        )

    return parts, centro_mat


def build_spindle():
    """Fuseau mitotique : deux pôles et leurs faisceaux de fibres."""
    fiber_mat = make_emissive("Mat_Fibre_Fuseau", THEME["primary"], strength=0.50)
    pole_mat = make_emissive("Mat_Pole_Fuseau", THEME["primary"], strength=1.00)

    parts = {}
    for side, tag in ((-1.0, "G"), (1.0, "D")):
        pole = Vector((side * POLE_X, 0.0, 0.0))
        parts[f"pole_{tag}"] = _ellipsoid(
            f"Pole_{tag}", tuple(pole), (0.070, 0.070, 0.070), pole_mat,
            segments=24, rings=14)

        for j in range(6):
            a_start = math.tau * j / 6.0
            a_end = math.tau * (j + 0.5) / 6.0
            p0 = pole + Vector((0.0,
                                0.070 * math.cos(a_start),
                                0.070 * math.sin(a_start)))
            p1 = Vector((side * 0.196,
                         0.022 * math.cos(a_end),
                         0.022 * math.sin(a_end)))
            parts[f"fibre_{tag}{j}"] = _fiber(
                f"Fibre_{tag}{j:02d}", p0, p1, 0.0080, fiber_mat)

    return parts


# ------------------------------------------------------------------ animation
def animate_pulse(core, frames_total, period=150.0, amplitude=0.075):
    """Pouls léger du centromère : échelle + intensité d'émission, en phase."""
    sx, sy, sz = CENTRO_SCALE
    mat = core.data.materials[0]
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    strength = bsdf.inputs["Emission Strength"]
    base_strength = strength.default_value

    for f in range(0, frames_total + 1, 8):
        k = 1.0 + amplitude * 0.5 * (1.0 - math.cos(math.tau * f / period))
        _key(core, "scale", f, (sx * k, sy * k, sz * k))
        strength.default_value = base_strength * (0.88 + 0.20 * (k - 1.0) / amplitude)
        strength.keyframe_insert(data_path="default_value", frame=f)

    _bezier(core)
    if mat.node_tree.animation_data and mat.node_tree.animation_data.action:
        for fc in mat.node_tree.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = "AUTO_CLAMPED"
                kp.handle_right_type = "AUTO_CLAMPED"


def animate_camera(cam, rig, frames_total, orbit_deg=130.0):
    """Turntable 130° + dolly-in doux vers le centromère (BEZIER)."""
    half = math.radians(orbit_deg * 0.5)
    mid_frame = int(frames_total * 0.5)

    _key(rig, "rotation_euler", 0, (0.0, 0.0, -half))
    _key(rig, "rotation_euler", mid_frame, (0.0, 0.0, -half * 0.03))
    _key(rig, "rotation_euler", frames_total, (0.0, 0.0, half))
    _bezier(rig)

    # cadrage : large au départ (le fuseau entier est visible) → serré sur le X
    dolly = (
        (0, (0.0, -10.20, 3.60)),
        (int(frames_total * 0.5), (0.0, -8.45, 2.55)),
        (frames_total, (0.0, -7.00, 1.55)),
    )
    for f, loc in dolly:
        _key(cam, "location", f, loc)
    _bezier(cam)


# ------------------------------------------------------------------ scène
def build_scene():
    clear_scene()
    set_world_background(strength=0.55)
    cam, target = setup_camera(location=(0.0, -10.20, 3.60),
                               target=(0.0, 0.0, -0.15), focal_length=55)

    rig = bpy.data.objects.new("EDUAI_CameraRig", None)
    rig.empty_display_size = 0.4
    bpy.context.scene.collection.objects.link(rig)
    cam.parent = rig

    # Tri-point du thème, la lumière d'appoint neutre (argent) sert de dominante
    # pour que le cyan génétique des chromatides reste fidèle ; la clé violette
    # garde l'identité EDUAI.
    setup_three_point_lighting(
        key_color=THEME["primary"],
        fill_color=THEME["tertiary"],
        rim_color=THEME["secondary"],
        energy=(700, 820, 560),
    )

    _, centro_mat = build_chromosome()
    build_spindle()
    return cam, rig


def _tune_cycles(scene, samples):
    """Réglages Cycles CPU : peu de rebonds, échantillonnage adaptatif."""
    cy = scene.cycles
    cy.samples = samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = 0.02
    cy.max_bounces = 3
    cy.diffuse_bounces = 2
    cy.glossy_bounces = 2
    cy.transmission_bounces = 1
    cy.transparent_max_bounces = 2
    cy.volume_bounces = 0
    # OIDN est très lent sur ce CPU (~45 s à 960×540) : on préfère les échantillons.
    cy.use_denoising = False
    cy.tile_size = 256


def _cli():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    opts = {"output": "//S05.mp4", "frames": "0-1125", "engine": None,
            "res": 100, "still": None, "still_frame": 480, "samples": 32}
    i = 0
    while i < len(argv):
        a = argv[i]
        nxt = argv[i + 1] if i + 1 < len(argv) else None
        if a == "--output" and nxt:
            opts["output"] = nxt
            i += 2
        elif a == "--frames" and nxt:
            opts["frames"] = nxt
            i += 2
        elif a == "--engine" and nxt:
            opts["engine"] = nxt
            i += 2
        elif a == "--res" and nxt:
            opts["res"] = int(nxt)
            i += 2
        elif a == "--samples" and nxt:
            opts["samples"] = int(nxt)
            i += 2
        elif a == "--still" and nxt:
            opts["still"] = nxt
            i += 2
        elif a == "--still-frame" and nxt:
            opts["still_frame"] = int(nxt)
            i += 2
        else:
            i += 1
    return opts


def main():
    opts = _cli()
    start, end = (int(x) for x in opts["frames"].split("-"))
    frames_total = end - start

    cam, rig = build_scene()
    scene = render_settings(engine=opts["engine"])
    scene.render.fps = FPS
    scene.render.fps_base = 1.0
    # rendu fidèle aux couleurs du thème (AgX délaverait le cyan et l'orchidée)
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    _tune_cycles(scene, opts["samples"])

    core = bpy.data.objects["Centromere"]
    animate_pulse(core, frames_total)
    animate_camera(cam, rig, frames_total)

    scene.frame_set(start)

    if opts["still"]:
        still = os.path.abspath(opts["still"])
        scene.frame_set(opts["still_frame"])
        render_still(still, engine=opts["engine"], samples=opts["samples"],
                     resolution_scale=opts["res"])
        print(f"[S05] image fixe : {still} (frame {opts['still_frame']})")
        return

    output = os.path.abspath(opts["output"])
    os.makedirs(os.path.dirname(output), exist_ok=True)
    print(f"[S05] rendu {start}-{end} ({frames_total / FPS:.2f} s) → {output}")
    render_animation(output, start, end)


if __name__ == "__main__":
    main()
