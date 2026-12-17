# -*- coding: utf-8 -*-
"""
S12 — Lyse de la cellule cible (3D) (Blender 4.x headless)
Cellule cible infectée (build_somatic_cell(scale=1.2)) + LT cytotoxique sphérique
s'approchant -> déploiement de canaux de perforine sur la membrane -> fuite de
particules et affaissement/lyse de la cellule cible.
Durée cible : 22.0 s (660 frames à 30 fps). Zéro texte dans la 3D.
"""
import math
import os
import pathlib
import random
import sys

BL_DIR = str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "blender")
sys.path.insert(0, BL_DIR)

import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    THEME, clear_scene, make_emissive, make_glass, make_organic,
    parse_cli_args, render_animation, render_settings, render_still,
    set_world_background, setup_camera, setup_three_point_lighting,
)
from library.cells import build_somatic_cell  # noqa: E402

SEED = 202612


def _smooth(obj):
    for poly in obj.data.polygons:
        poly.use_smooth = True


def build_ltc(start_loc):
    """Construit le LT cytotoxique sphérique avec noyau et granules de perforine."""
    ltc_mem = make_glass("eduai_ltc_membrane", THEME["biology"], roughness=0.08, ior=1.36)
    ltc_nuc = make_emissive("eduai_ltc_nucleus", THEME["primary"], strength=1.8)
    gran_mat = make_emissive("eduai_ltc_granule", THEME["warning"], strength=2.6)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=24, radius=0.68, location=start_loc)
    body = bpy.context.active_object
    body.name = "LTc_Membrane"
    body.data.materials.append(ltc_mem)
    _smooth(body)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.34,
                                         location=(start_loc[0] + 0.1, start_loc[1], start_loc[2]))
    nuc = bpy.context.active_object
    nuc.name = "LTc_Nucleus"
    nuc.data.materials.append(ltc_nuc)
    _smooth(nuc)
    nuc.parent = body
    nuc.matrix_parent_inverse = body.matrix_world.inverted()

    granules = []
    for i in range(6):
        ang = i * (2 * math.pi / 6)
        loc = (
            start_loc[0] - 0.32,
            start_loc[1] + 0.24 * math.cos(ang),
            start_loc[2] + 0.24 * math.sin(ang),
        )
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.065, location=loc)
        g = bpy.context.active_object
        g.name = f"LTc_Granule_{i:02d}"
        g.data.materials.append(gran_mat)
        _smooth(g)
        g.parent = body
        g.matrix_parent_inverse = body.matrix_world.inverted()
        granules.append(g)

    return body, granules


def build_perforin_channels(target_center):
    """Construit 6 canaux cylindriques de perforine autour de la zone de contact."""
    perf_mat = make_emissive("eduai_perforin_channel", THEME["warning"], strength=3.0)
    channels = []
    for i in range(6):
        ang = i * (2 * math.pi / 6)
        # Position cible sur la face droite (x ~ +1.15) de la cellule cible
        y_off = 0.26 * math.cos(ang)
        z_off = 0.26 * math.sin(ang)
        loc = (target_center[0] + 1.15, target_center[1] + y_off, target_center[2] + z_off)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=24, radius=0.075, depth=0.34,
            location=loc, rotation=(0, math.pi / 2, 0),
        )
        ch = bpy.context.active_object
        ch.name = f"Perforin_Channel_{i:02d}"
        ch.data.materials.append(perf_mat)
        _smooth(ch)
        channels.append((ch, loc))
    return channels


def build_lysis_particles(target_center):
    """Particules cytoplasmiques s'échappant par les pores lors de la lyse."""
    part_mat = make_emissive("eduai_lysis_particle", THEME["danger"], strength=2.4)
    particles = []
    for i in range(18):
        p_start = (
            target_center[0] + random.uniform(-0.3, 0.7),
            target_center[1] + random.uniform(-0.4, 0.4),
            target_center[2] + random.uniform(-0.4, 0.4),
        )
        p_end = (
            target_center[0] + random.uniform(1.6, 3.2),
            target_center[1] + random.uniform(-1.5, 1.5),
            target_center[2] + random.uniform(-1.3, 1.3),
        )
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.045, location=p_start)
        p = bpy.context.active_object
        p.name = f"Lysis_Particle_{i:02d}"
        p.data.materials.append(part_mat)
        particles.append((p, p_start, p_end))
    return particles


def animate_scene(target_cell, ltc_body, channels, particles, cam, frames_total):
    """Animation complète sur frames_total (660 frames = 22 s)."""
    f_contact = int(frames_total * 0.28)   # ~185 : contact LTc-cible
    f_pores = int(frames_total * 0.50)     # ~330 : ouverture des canaux perforine
    f_lysis_end = int(frames_total * 0.92) # ~607 : lyse et échappement

    # 1) Approche du LT cytotoxique (visible dès la frame 0)
    ltc_body.location = (2.6, 0.0, 0.2)
    ltc_body.keyframe_insert(data_path="location", frame=0)
    ltc_body.location = (1.35, 0.0, 0.06)
    ltc_body.keyframe_insert(data_path="location", frame=f_contact)
    ltc_body.location = (1.42, 0.12, 0.1)
    ltc_body.keyframe_insert(data_path="location", frame=frames_total)

    # 2) Déploiement des canaux de perforine (cachés dans le LTc avant contact)
    for idx, (ch, target_loc) in enumerate(channels):
        ch.location = (target_loc[0] + 0.65, target_loc[1], target_loc[2])
        ch.scale = (0.001, 0.001, 0.001)
        ch.keyframe_insert(data_path="location", frame=0)
        ch.keyframe_insert(data_path="scale", frame=0)
        ch.keyframe_insert(data_path="location", frame=f_contact - 10)
        ch.keyframe_insert(data_path="scale", frame=f_contact - 10)

        arrive_f = f_contact + 30 + idx * 10
        ch.location = target_loc
        ch.scale = (1.0, 1.0, 1.0)
        ch.keyframe_insert(data_path="location", frame=arrive_f)
        ch.keyframe_insert(data_path="scale", frame=arrive_f)

        ch.scale = (1.0, 1.45, 1.45)
        ch.keyframe_insert(data_path="scale", frame=f_pores + 40)

    # 3) Fuite des particules par les canaux
    for idx, (p, p_start, p_end) in enumerate(particles):
        t0 = f_pores - 20 + (idx % 6) * 14
        t1 = min(f_lysis_end, t0 + 180)
        p.location = p_start
        p.scale = (0.001, 0.001, 0.001)
        p.keyframe_insert(data_path="location", frame=0)
        p.keyframe_insert(data_path="scale", frame=0)
        p.keyframe_insert(data_path="location", frame=max(0, t0 - 1))
        p.keyframe_insert(data_path="scale", frame=max(0, t0 - 1))

        p.scale = (1.0, 1.0, 1.0)
        p.keyframe_insert(data_path="scale", frame=t0 + 12)

        p.location = p_end
        p.scale = (0.35, 0.35, 0.35)
        p.keyframe_insert(data_path="location", frame=t1)
        p.keyframe_insert(data_path="scale", frame=t1)

    # 4) Affaissement de la cellule cible (lyse)
    for name in ("membrane", "cytoplasm"):
        obj = target_cell["objects"].get(name)
        if obj is not None:
            orig_scale = tuple(obj.scale)
            obj.keyframe_insert(data_path="scale", frame=f_pores)
            obj.scale = (orig_scale[0] * 0.68, orig_scale[1] * 0.62, orig_scale[2] * 0.58)
            obj.keyframe_insert(data_path="scale", frame=f_lysis_end)

    # 5) Caméra : plan large puis dolly-in doux
    cam.location = (0.6, -7.2, 1.9)
    cam.keyframe_insert(data_path="location", frame=0)
    cam.location = (1.0, -5.2, 1.35)
    cam.keyframe_insert(data_path="location", frame=frames_total)


def main():
    random.seed(SEED)
    output, frame_start, frame_end = parse_cli_args()
    output = os.path.abspath(output)
    frames_total = max(1, frame_end - frame_start)

    clear_scene()
    set_world_background(strength=0.35)
    cam, _ = setup_camera(location=(0.6, -7.2, 1.9), target=(0.4, 0.0, 0.0), focal_length=48)
    setup_three_point_lighting()

    # Cellule cible infectée décalée à gauche
    target_cell = build_somatic_cell(scale=1.2)
    shift = (-0.7, 0.0, 0.0)
    for obj in target_cell["objects"].values():
        obj.location = (
            obj.location[0] + shift[0],
            obj.location[1] + shift[1],
            obj.location[2] + shift[2],
        )

    ltc_body, _ = build_ltc((2.6, 0.0, 0.2))
    channels = build_perforin_channels(shift)
    particles = build_lysis_particles(shift)

    animate_scene(target_cell, ltc_body, channels, particles, cam, frames_total)

    if output.lower().endswith(".png"):
        bpy.context.scene.frame_set(int(frames_total * 0.58))
        render_still(output, samples=24, resolution_scale=50)
    else:
        render_settings(resolution=(1920, 1080), samples=48)
        render_animation(output, frame_start, frame_end)


if __name__ == "__main__":
    main()
