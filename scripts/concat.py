#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.6 — Fusion des scènes rendues (concat déterministe)
==========================================================================
Remplace la manipulation ffmpeg manuelle que seul pipelines/06 documentait :
la concat est désormais un vrai CLI reproductible (zéro LLM).

    python scripts/concat.py output/<slug>            # scenes.txt + merged.mp4 + vérif ffprobe
    python scripts/concat.py output/<slug> --list     # régénère scenes.txt sans exécuter ffmpeg
    python scripts/concat.py output/<slug> --force    # écrase merged.mp4 existant

Entrées  : output/<slug>/render/scenes/Sxx.mp4 (ordre = storyboard.json)
Sorties  : output/<slug>/render/scenes.txt + output/<slug>/render/merged.mp4
Contrôle : durée ffprobe vs storyboard.totalDuration (±2s) — code sortie 0/1.
"""
import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

try:
    from ffmpeg_util import FFMPEG, FFPROBE
except ImportError:
    FFMPEG, FFPROBE = "ffmpeg", "ffprobe"


def log(msg):
    print(f"concat ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def probe_duration(path):
    try:
        out = subprocess.run(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=60)
        return float(out.stdout.strip())
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description="fusion des scènes en merged.mp4 (v3.6)")
    ap.add_argument("lesson_dir")
    ap.add_argument("--list", action="store_true", help="écrit scenes.txt sans exécuter ffmpeg")
    ap.add_argument("--force", action="store_true", help="écrase merged.mp4 existant")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log(f"erreur: {sb_path} absent")
        sys.exit(1)
    sb = load_json(sb_path)
    slug = sb["slug"]
    render_dir = os.path.join(lesson_dir, "render")
    scenes_dir = os.path.join(render_dir, "scenes")
    os.makedirs(scenes_dir, exist_ok=True)

    order, missing = [], []
    for s in sb.get("scenes", []):
        p = os.path.join(scenes_dir, f"{s['id']}.mp4")
        if os.path.exists(p):
            order.append(p)
        else:
            missing.append(f"{s['id']}.mp4")

    if missing:
        log(f"scènes manquantes ({len(missing)}): {', '.join(missing)}")
        log("→ rendre d'abord les scènes manquantes (scene.json → renderCommand) puis relancer.")
        sys.exit(1)
    if not order:
        log("aucune scène rendue dans render/scenes/")
        sys.exit(1)

    list_path = os.path.join(render_dir, "scenes.txt")
    rel_scenes = os.path.relpath(scenes_dir, render_dir)
    with open(list_path, "w", encoding="utf-8") as f:
        for p in order:
            f.write(f"file '{rel_scenes}/{os.path.basename(p)}'\n")
    log(f"scenes.txt: {len(order)} scènes dans l'ordre du storyboard (relatif à {rel_scenes}/)")

    if args.list:
        return

    merged = os.path.join(render_dir, "merged.mp4")
    if os.path.exists(merged) and not args.force:
        log(f"{os.path.relpath(merged, ROOT)} existe déjà — --force pour écraser")
        sys.exit(0)

    cmd = [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", list_path,
           "-c", "copy", merged]
    log("ffmpeg concat en cours...")
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if proc.returncode != 0:
        log("échec ffmpeg:\n" + (proc.stderr or "")[-500:])
        sys.exit(1)

    dur = probe_duration(merged)
    expected = sb.get("totalDuration")
    log(f"merged.mp4 prêt — {os.path.relpath(merged, ROOT)}")
    if dur and expected:
        delta = abs(dur - expected)
        status = "OK" if delta <= 2.0 else "HORS TOLÉRANCE"
        log(f"durée ffprobe {dur:.2f}s vs storyboard {expected}s → {status} (Δ {delta:.2f}s)")
        if delta > 2.0:
            sys.exit(1)
    log("étape suivante: python engines/mastering/master.py "
        f"{os.path.relpath(lesson_dir, ROOT)} --profile standard")


if __name__ == "__main__":
    main()
