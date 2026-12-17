# -*- coding: utf-8 -*-
"""
S06 — Loader de rendu à partir du cache .blend (Blender 4.x headless).
Charge S06-cache.blend (scène déjà construite : géométrie, matériaux,
éclairage, keyframes) et rend uniquement les frames demandées.

Usage :
  blender --background --python loader.py -- --output S06-pN.mp4 --frames A-B

Variables d'environnement :
  EDUAI_FORCE_STANDARD=1   force le profil standard (128 échantillons, 1080p)
  EDUAI_CYCLES_SAMPLES=<n> surcharge le nombre d'échantillons Cycles
"""
import os
import sys

BL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))), "engines", "blender")
sys.path.insert(0, BL_DIR)

import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    parse_cli_args,
    render_settings,
    render_animation,
)

_cache_blend = os.path.join(os.path.dirname(os.path.abspath(__file__)), "S06-cache.blend")

if not os.path.exists(_cache_blend):
    print(f"[S06-loader] ERREUR: cache introuvable : {_cache_blend}")
    sys.exit(1)

bpy.ops.wm.open_mainfile(filepath=_cache_blend)
scene = bpy.context.scene

output, f_start, f_end = parse_cli_args()
scene.frame_start = f_start
scene.frame_end = f_end

n_frames = f_end - f_start + 1
_force_std = os.environ.get("EDUAI_FORCE_STANDARD") == "1"
profile = "draft" if (n_frames <= 240 and not _force_std) else "standard"
render_settings(profile=profile, engine="cycles")

_samp_env = int(os.environ.get("EDUAI_CYCLES_SAMPLES", "0") or 0)
if _samp_env > 0:
    scene.cycles.samples = _samp_env

# EDUAI_FAST=1 : désactive le subsurface (très coûteux en Cycles CPU) sur tous
# les matériaux — rendu plus rapide, qualité encore acceptable sur matériaux
# plats avec le débrouilleur activé.
if os.environ.get("EDUAI_FAST") == "1":
    for _mat in bpy.data.materials:
        if _mat.use_nodes:
            for _node in _mat.node_tree.nodes:
                if _node.type == "BSDF_PRINCIPLED":
                    for _inp in ("Subsurface Weight", "Subsurface"):
                        if _inp in _node.inputs:
                            _node.inputs[_inp].default_value = 0.0

# EDUAI_BOUNCES : réduit les rebonds de lumière (défaut 12 → accélère le CPU
# surtout avec les matériaux verre/transmission de l'albuginée et du scrotum)
_bounces_env = int(os.environ.get("EDUAI_BOUNCES", "0") or 0)
if _bounces_env > 0:
    scene.cycles.max_bounces = _bounces_env
    scene.cycles.diffuse_bounces = _bounces_env
    scene.cycles.glossy_bounces = _bounces_env
    scene.cycles.transmission_bounces = _bounces_env

render_animation(output, f_start, f_end)
print(f"[S06-loader] rendu terminé : {output} ({profile}, frames {f_start}-{f_end})")
