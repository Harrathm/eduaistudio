# -*- coding: utf-8 -*-
"""تجربة بُناة مكتبة 3D (U1) خارج مخزن U7 — معاينة واحدة لكل بنّاء.

الاستعمال (من جذر الاستوديو):
    blender --background --python output/library-showcase/blender/try_builders.py -- --model testis
    blender --background --python output/library-showcase/blender/try_builders.py -- --model dna --engine cycles --res 50

لا يكتب شيئاً داخل library/ — كل المخرجات في output/library-showcase/blender/out/.
"""
import argparse
import math
import os
import sys
from pathlib import Path

import bpy
import mathutils


def studio_root() -> Path:
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "organs.py").exists():
            return p
    raise SystemExit("[eduai] جذر الاستوديو غير موجود")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import (  # noqa: E402
    clear_scene,
    render_still,
    set_world_background,
    setup_camera,
    setup_three_point_lighting,
)
from library.cells import build_neuron  # noqa: E402
from library.immunity import build_antibody  # noqa: E402
from library.molecular import build_dna_helix  # noqa: E402
from library.organs import build_testis  # noqa: E402
from library.phenomena import build_hormonal_axis  # noqa: E402

# المفتاح ← (استدعاء البنّاء، اتجاه الكاميرا)
MODELS = {
    "testis": (lambda: build_testis(with_cross_section=True, scale=1.0), (1.0, -1.35, 0.6)),
    "neuron": (lambda: build_neuron(scale=1.0), (0.6, -1.3, 0.8)),
    "antibody": (lambda: build_antibody(scale=1.0), (1.0, -1.3, 0.5)),
    "dna": (lambda: build_dna_helix(scale=1.0, base_pairs=14, turns=1.75), (1.0, -1.35, 0.55)),
    "hormonal-axis": (lambda: build_hormonal_axis(scale=1.0, particle_count=12), (0.3, -1.4, 0.6)),
}

FOCAL = 50.0
SENSOR_HALF = 18.0  # نصف مستشعر 36mm


def frame_all(direction):
    """يحسب مركز المشهد ونصف قطره ثم يضع الكاميرا على بعد يُظهره كاملاً."""
    bpy.context.view_layer.update()
    mins, maxs = [1e9] * 3, [-1e9] * 3
    for obj in bpy.context.scene.objects:
        if obj.type not in {"MESH", "CURVE", "SURFACE", "META", "FONT"}:
            continue
        for corner in obj.bound_box:
            wc = obj.matrix_world @ mathutils.Vector(corner)
            for i in range(3):
                mins[i] = min(mins[i], wc[i])
                maxs[i] = max(maxs[i], wc[i])
    center = tuple((mins[i] + maxs[i]) / 2 for i in range(3))
    radius = 0.5 * math.sqrt(sum((maxs[i] - mins[i]) ** 2 for i in range(3)))
    half_fov = math.atan(SENSOR_HALF / FOCAL)
    dist = 1.12 * radius / math.sin(half_fov)
    vec = mathutils.Vector(direction).normalized()
    return tuple(center[i] + vec[i] * dist for i in range(3)), center


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="EDUAI — تجربة بُناة مكتبة 3D")
    parser.add_argument("--model", required=True, choices=sorted(MODELS))
    parser.add_argument("--out", default=str(Path(__file__).resolve().parent / "out"))
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"))
    parser.add_argument("--res", type=int, default=50)
    parser.add_argument("--samples", type=int, default=32)
    args = parser.parse_args(argv)

    build, direction = MODELS[args.model]
    clear_scene()
    asset = build()
    location, center = frame_all(direction)
    set_world_background()
    setup_camera(location=location, target=center, focal_length=FOCAL)
    setup_three_point_lighting()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    render_still(out_dir / f"{args.model}.png", engine=args.engine,
                 samples=args.samples, resolution_scale=args.res)
    print(f"[eduai] {args.model}: {len(asset['objects'])} كائن — center={asset['center']}")


if __name__ == "__main__":
    main()
