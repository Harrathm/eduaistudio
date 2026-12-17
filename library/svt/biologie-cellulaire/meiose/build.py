# -*- coding: utf-8 -*-
"""U7 · v2.5 — بناء الأصل «Méiose — étapes clés de la prophase I à l'anaphase II» (svt-cellule-meiose).

الاستعمال:
    blender --background --python build.py              # يحفظ meiose.blend
    blender --background --python build.py -- --preview  # + معاينة preview.png
    blender --background --python build.py -- --preview --engine cycles  # CPU/RDP بلا GPU
    blender --background --python build.py -- --preview --stage anaphase-1  # أي مرحلة

يستدعي البنّاء البارامتري الجاهز: engines/blender/library/phenomena.py → build_meiosis_stage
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
from library.phenomena import build_meiosis_stage  # noqa: E402


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"),
                        help="cycles = رندر على المعالج — يعمل في RDP/الأجهزة الافتراضية بلا GPU")
    parser.add_argument("--res", type=int, default=100,
                        help="مقياس دقة المعاينة بالمئة (50 = نصف الدقة، أسرع)")
    parser.add_argument("--stage", default="prophase-1",
                        choices=("prophase-1", "metaphase-1", "anaphase-1", "telophase-1", "metaphase-2", "anaphase-2", "telophase-2"),
                        help="المرحلة الابتدائية للمشهد")
    args = parser.parse_args(argv)

    asset = build_meiosis_stage(stage=args.stage, scale=1.0)
    set_world_background()
    setup_camera(location=(3.6, -4.8, 2.0), target=(0, 0, 0), focal_length=55)
    setup_three_point_lighting()

    out = Path(__file__).resolve().parent
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "meiose.blend"))
    print("[eduai] objects:", ", ".join(asset["objects"].keys()))

    if args.preview:
        render_still(out / "preview.png", engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
