# -*- coding: utf-8 -*-
"""U7 · v2.5 — بناء الأصل «Action enzymatique — modèle clé-serrure en trois états» (svt-cellule-enzyme).

الاستعمال:
    blender --background --python build.py              # يحفظ action-enzymatique.blend
    blender --background --python build.py -- --preview  # + معاينة preview.png
    blender --background --python build.py -- --preview --engine cycles  # CPU/RDP بلا GPU
    blender --background --python build.py -- --preview --stage free     # free|complex|products

يستدعي البنّاء البارامتري الجاهز: engines/blender/library/molecular.py → build_enzyme_reaction
"""
import argparse
import os
import sys
from pathlib import Path

import bpy


def studio_root():
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "organs.py").exists():
            return p
    raise SystemExit("[eduai] جذر الاستوديو غير موجود — ضع build.py تحت library/")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import render_still, set_world_background, setup_camera, setup_three_point_lighting  # noqa: E402
from library.molecular import build_enzyme_reaction  # noqa: E402


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"),
                        help="cycles = رندر على المعالج — يعمل في RDP/الأجهزة الافتراضية بلا GPU")
    parser.add_argument("--res", type=int, default=100,
                        help="مقياس دقة المعاينة بالمئة (50 = نصف الدقة، أسرع)")
    parser.add_argument("--stage", default="complex",
                        choices=("free", "complex", "products"),
                        help="المرحلة الابتدائية للمشهد")
    args = parser.parse_args(argv)

    asset = build_enzyme_reaction(stage=args.stage, scale=1.0)
    set_world_background()
    setup_camera(location=(3.8, -4.6, 2.2), target=(0, 0, 0.1), focal_length=55)
    setup_three_point_lighting()

    out = Path(__file__).resolve().parent
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "action-enzymatique.blend"))
    print("[eduai] objects:", ", ".join(asset["objects"].keys()))

    if args.preview:
        render_still(out / "preview.png", engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
