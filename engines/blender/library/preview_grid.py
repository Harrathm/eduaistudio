# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.7 — لوحة معاينة بنّائي مكتبة 3D دفعة واحدة
===============================================================================
يبني كل بنّاء في مكتبة U1 بمعامله الافتراضية، يركّب الكاميرا والإضاءة
تلقائياً، ويرندر مصغّر PNG صغيراً لكل بنّاء في library/previews/ ثم يكتب
previews/INDEX.json — فيصبح اختيار الأصل قراراً بصرياً فورياً بدل بناء
تجريبي لكل مرشح.

الاستعمال (من جذر engines/blender بعد فتح Blender headless):

    blender --background --python library/preview_grid.py \
        -- --profile draft --out library/previews

    # بنّاء واحد فقط:
    blender --background --python library/preview_grid.py \
        -- --only volcano --profile draft

اللوحات: draft (الافتراضي — أسرع ~5x) | standard | final.
الملف يُشغّل داخل Blender حصراً (يستورد bpy) ويُتخطى إن نُفّذ ببايثون عادي.
"""
import os
import sys

import bpy

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)          # engines/blender — لاستيراد eduai_materials
sys.path.insert(0, os.path.join(_HERE, "library"))  # وحدات المكتبة مباشرة

from eduai_materials import (  # noqa: E402
    set_world_background, setup_camera, setup_three_point_lighting,
    render_still, clear_scene,
)

# ---------------------------------------------------------------- السجل
# كل مدخل: (اسم البنّاء، الوحدة، kwargs الافتراضية للمعاينة).
# أضف بنّاءً جديداً هنا ليظهر في اللوحة — أو شغّل --scan لاكتشافه آليا.
REGISTRY = [
    # geology.py — v3.7
    ("earth_cutaway",   "geology", {}),
    ("volcano",         "geology", {"stage": "erupting"}),
    ("plate_boundary",  "geology", {"kind": "convergent"}),
    ("fold_structure",  "geology", {"kind": "anticline"}),
    ("fault_structure", "geology", {"kind": "normal"}),
    ("strata_column",   "geology", {"unconformity": 3}),
    ("crystal_lattice", "geology", {"kind": "nacl"}),
    ("fossil",          "geology", {"kind": "ammonite"}),
    ("rock_specimen",   "geology", {"kind": "igneous"}),
    ("seismic_waves",   "geology", {}),
    # bio_advanced.py — v3.7
    ("mitochondrion",       "bio_advanced", {}),
    ("plasma_membrane",     "bio_advanced", {"transport": "active"}),
    ("dna_replication",     "bio_advanced", {"stage": "elongation"}),
    ("transcription",       "bio_advanced", {"stage": "elongation"}),
    ("ecosystem_diorama",   "bio_advanced", {}),
]

# مواقيت الكاميرا التجريبية لكل بنّاء — الافتراضي: أمامي مائل
CAMERA_HINTS = {
    "earth_cutaway":   ((2.9, -3.1, 1.9), 44),
    "volcano":         ((2.6, -4.4, 2.2), 46),
    "plate_boundary":  ((0.0, -4.6, 1.5), 50),
    "fold_structure":  ((0.8, -4.6, 1.4), 55),
    "fault_structure": ((1.0, -4.8, 1.2), 52),
    "strata_column":   ((1.6, -3.4, 0.6), 50),
    "crystal_lattice": ((2.2, -2.9, 2.0), 52),
    "fossil":          ((1.6, -3.2, 1.6), 48),
    "rock_specimen":   ((1.6, -3.0, 1.8), 50),
    "seismic_waves":   ((1.4, -4.6, 2.4), 46),
    "ecosystem_diorama": ((2.4, -4.4, 2.6), 44),
}


def build_one(name, module_name, kwargs):
    """يستدعي بنّاءً ويعيد قاموس العقد — رسالة واضحة إن غاب."""
    try:
        module = __import__(module_name)
    except ImportError as exc:
        return None, f"تعذر استيراد {module_name}: {exc}"
    fn = getattr(module, f"build_{name}", None)
    if fn is None:
        return None, f"build_{name} غير موجود في {module_name}"
    try:
        return fn(**kwargs), None
    except Exception as exc:  # noqa: BLE001 — تقرير لكل بنّاء على حدة
        return None, f"فشل البناء: {exc}"


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    out_dir = os.path.join(_HERE, "library", "previews")
    profile = "draft"
    only = None
    it = iter(argv)
    for a in it:
        if a == "--out":
            out_dir = next(it, out_dir)
        elif a == "--profile":
            profile = next(it, profile)
        elif a == "--only":
            only = next(it, None)
    os.makedirs(out_dir, exist_ok=True)

    entries, failures = [], []
    for name, module_name, kwargs in REGISTRY:
        if only and only not in name:
            continue
        clear_scene()
        built, err = build_one(name, module_name, kwargs)
        if err:
            print(f"[previews] ✗ {name}: {err}")
            failures.append({"name": name, "module": module_name,
                             "error": err})
            continue
        set_world_background()
        cam_loc, focal = CAMERA_HINTS.get(name, ((2.2, -4.4, 1.8), 50))
        center = built.get("center", (0, 0, 0))
        setup_camera(location=cam_loc, target=center, focal_length=focal)
        setup_three_point_lighting()
        shot = os.path.join(out_dir, f"{module_name}__{name}.png")
        try:
            render_still(shot, profile=profile)
            entries.append({"name": name, "module": module_name,
                            "params": kwargs, "shot": shot})
        except Exception as exc:  # noqa: BLE001
            failures.append({"name": name, "module": module_name,
                             "error": f"رندر: {exc}"})

    import json
    index_path = os.path.join(out_dir, "INDEX.json")
    with open(index_path, "w", encoding="utf-8") as fh:
        json.dump({"$comment": "مولّد آلي من preview_grid.py — لا تحرر يدوياً",
                   "profile": profile, "builders": entries,
                   "failures": failures}, fh, ensure_ascii=False, indent=1)
    print(f"[previews] تم: {len(entries)} مصغّراً في {out_dir}"
          + (f" — فشل {len(failures)}" if failures else ""))


if __name__ == "__main__" and "bpy" in sys.modules:
    main()
