# -*- coding: utf-8 -*-
"""U7 · v2.5 — بناء الأصل «Lymphocyte B — récepteurs BCR et molécules MHC-II» (svt-immunite-lymphocyte-b).

الاستعمال:
    blender --background --python build.py              # يحفظ lymphocyte-b.blend
    blender --background --python build.py -- --preview  # + معاينة preview.png
    blender --background --python build.py -- --preview --engine cycles  # CPU/RDP بلا GPU

يستدعي البنّاء البارامتري الجاهز: engines/blender/library/immunity.py → build_lymphocyte_b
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
from library.immunity import build_lymphocyte_b  # noqa: E402


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default=os.environ.get("EDUAI_ENGINE", "eevee"),
                        help="cycles = رندر على المعالج — يعمل في RDP/الأجهزة الافتراضية بلا GPU")
    parser.add_argument("--res", type=int, default=100,
                        help="مقياس دقة المعاينة بالمئة (50 = نصف الدقة، أسرع)")
    args = parser.parse_args(argv)

    asset = build_lymphocyte_b(scale=1.0)
    set_world_background()
    setup_camera(location=(3.4, -4.6, 2.0), target=(0, 0, 0), focal_length=55)
    setup_three_point_lighting()

    out = Path(__file__).resolve().parent
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "lymphocyte-b.blend"))
    print("[eduai] objects:", ", ".join(asset["objects"].keys()))

    if args.preview:
        render_still(out / "preview.png", engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
