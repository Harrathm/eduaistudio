#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 4: مولد المشاهد (Scene Generator)
================================================================
يحوّل كل مشهد من storyboard.json المعتمد إلى وحدة إنتاج مستقلة:

    output/<slug>/scenes/Sxx-<type>/
    ├── scene.json     البيانات المطابقة للمخطط (بوابة validate.py)
    ├── preview.md     وصف بصري + ملاحظات حركة + نص صوتي + قائمة تحقق
    └── scene.py       (manim/blender فقط) هيكل كود جاهز للتعبئة

مشاهد Remotion تُولد داخل المحرك نفسه (حيث يعيش السجل المركزي):
    engines/remotion2d/src/scenes/<slug>/Sxx_<type>.tsx  + تسجيل تلقائي

قواعد:
- لا يعمل إلا على مشاهد حصلت على موافقة (scenes[].reviewStatus == approved)
  — مع --only تُفحص الموافقة على المشاهد المطلوبة فقط (v3.6)
- لا يستبدل مجلد مشهد موجود إلا بعلم --force
- الكود المولد «هيكل توجيهي» يعبئه الوكيل المختص (motion-designer/manim-animator/
  blender-artist) — المولد يوفر السقالة والقرارات، لا الإبداع النهائي.

الاستعمال:
    python engines/scene-generator/generate.py output/<slug>
    python engines/scene-generator/generate.py output/<slug> --only S06
    python engines/scene-generator/generate.py output/<slug> --changed-only
    python engines/scene-generator/generate.py output/<slug> --dry-run

v3.6:
- بوابة الموافقة تُطبَّق على المشاهد المطلوبة فقط (--only) — تعديل مشهد واحد
  لا يشترط إعادة موافقة بقية الستوري بورد.
- كل scene.json يحمل inputHash (بصمة مصدر المشهد). --changed-only يعالج
  المشاهد الجديدة أو المتغيرة حصراً — لا إعادة توليد للمثلث بلا تغيير.
- إعادة التوليد تُحدّث scene.json وpreview.md دائماً، لكنها لا تمس كوداً
  إبداعياً مُعبأ مسبقاً (scene.py / .tsx) إلا بعلم --force.
"""
import argparse
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONFIG_PATH = os.path.join(ROOT, "config", "video.properties.json")
DESIGN_PATH = os.path.join(ROOT, "config", "storyboard.design.json")
SCENES_INDEX = os.path.join(ROOT, "engines", "remotion2d", "src", "scenes", "index.ts")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, lang_preset  # noqa: E402  (v2.3)


def log(msg):
    print(f"gen ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_design():
    """v3.5 — langage visuel design v2 (affiches de référence).

    Retourne {} si le fichier est absent : le générateur reste 100 % rétro-
    compatible avec les projets antérieurs à v3.5.
    """
    try:
        return load_json(DESIGN_PATH)
    except (OSError, json.JSONDecodeError):
        return {}


# نوع المشهد ← رقم اللوحة الاحتياطي حين لا يحمل المشهد حقل plan
_SCENE_PLAN_FALLBACK = {
    "intro": 1, "hook": 2, "objectives": 2, "concept": 3, "diagram": 3,
    "process": 4, "formula": 4, "3d": 4, "comparison": 4, "quiz": 4,
    "summary": 5, "outro": 6,
}


def plan_recipe(scene, design):
    """v3.5 — recette design de la planche du scène (config/storyboard.design.json).

    Retourne (n° de planche, liste de motifs, recette) — ('', [], '') si le
    design v2 n'est pas disponible (rétro-compatibilité).
    """
    if not design:
        return "", [], ""
    plan_no = scene.get("plan") or _SCENE_PLAN_FALLBACK.get(scene.get("type"), "")
    if not plan_no:
        return "", [], ""
    rec = design.get("plans6Recipes", {}).get(f"plan{plan_no}")
    if not rec:
        return plan_no, [], ""
    return plan_no, rec.get("motifs", []), rec.get("recette", "")


def kebab(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower())
    return re.sub(r"^-+|-+$", "", s) or "scene"


def pascal(s):
    return "".join(p.capitalize() for p in re.split(r"[^a-zA-Z0-9]+", s) if p)


# --------------------------------------------------------------- قوالب الكود

def remotion_stub(scene, chapter, comp_id, comp_name, meta_name, components, icons,
                  lang_key="ar", direction="rtl", design=None):
    """هيكل تركيبة Remotion — استيرادات منفصلة لكل مكوّن (كل مكوّن ملفه)."""
    base_imports = [
        'import React from "react";',
        'import { AbsoluteFill } from "remotion";',
        'import { SceneShell } from "../../components/SceneShell";',
        'import { AnimatedTitle } from "../../components/AnimatedTitle";',
    ]
    if icons:
        base_imports.append('import { Icon } from "../../components/Icon";')
        base_imports.append('import { domainColor } from "../../theme";')
    for c in sorted(set(components)):
        if c in ("AnimatedTitle", "Icon"):
            continue
        base_imports.append(f'import {{ {c} }} from "../../components/{c}";')
    imports = "\n".join(base_imports)

    if icons:
        icon_rows = "\n".join(
            f'          <Icon name="{i}" size={{72}} color={{accent}} delay={{12 + {n} * 6}} />'
            for n, i in enumerate(icons)
        )
    else:
        icon_rows = "          {/* أيقونات المشهد من assets/icons — <Icon name=... /> */}"

    ch_title = (chapter or {}).get("title") if isinstance(chapter, dict) else None
    chapter_attr = f'chapter="{ch_title}"' if ch_title else "chapter={null}"
    domain = chapter_domain(chapter)
    # v2.3: نص الشاشة بمفتاح لغة الدرس — لا مفتاح عربي صلب
    on_screen = scene.get("onScreenText", {}).get(lang_key, scene["title"])
    desc = scene.get("visualDescription", "").replace('\n', ' ')[:180]
    notes = scene.get("animationNotes", "").replace('\n', ' ')[:180]
    trans_in = scene.get("transitions", {}).get("in", "fade")
    trans_out = scene.get("transitions", {}).get("out", "fade")
    dur_frames = int(round(scene["duration"] * 30))
    # v3.5: عناصر تصميم اللوحة من design v2 (إن توفرت)
    plan_no, motifs, _recette = plan_recipe(scene, design or {})
    design_lines = ""
    if plan_no and motifs:
        design_lines = ("\n * عناصر التصميم (design v2 — اللوحة %02d):\n *   %s\n"
                        % (plan_no, " · ".join(motifs)))

    return f'''{imports}

/**
 * {scene['id']} — {scene['title']}
 * نُولد آلياً بواسطة Unit 4 (Scene Generator) — عبّئ التفاصيل البصرية.
 *
 * الوصف البصري (من الستوري بورد):
 *   {desc}
 *
 * ملاحظات الحركة:
 *   {notes}{design_lines}
 */
export const {comp_name}: React.FC = () => {{
  const accent = domainColor("{domain}");
  return (
    <AbsoluteFill style={{{{ alignItems: "center", justifyContent: "center", gap: 48 }}}}>
      <SceneShell {chapter_attr} domain="{domain}">
        <div style={{{{ display: "flex", flexDirection: "column", alignItems: "center", gap: 48 }}}}>
          <AnimatedTitle
            title="{on_screen}"
            domain="{domain}"
          />
{icon_rows}
          {{/* TODO(motion-designer): نفّذ الوصف البصري بالمكوّنات أعلاه
               واربط الانتقال {trans_in}/{trans_out} عبر TransitionStack
               اتجاه النص: {direction} (لغة الدرس {lang_key}) — راجع AGENTS.md §7 */}}
        </div>
      </SceneShell>
    </AbsoluteFill>
  );
}};

export const {meta_name} = {{
  id: "{comp_id}",
  durationInFrames: {dur_frames},
  component: {comp_name} as unknown as React.FC<Record<string, unknown>>,
  description: "{scene['title']} — {scene.get('type', '')} ({scene['duration']} ث)",
}};
'''


def chapter_domain(chapter):
    return (chapter or {}).get("domain", "biology") if isinstance(chapter, dict) else "biology"


def manim_stub(scene, class_name, chapter, lang_key="ar"):
    domain = chapter_domain(chapter)
    return f'''# -*- coding: utf-8 -*-
"""
{scene['id']} — {scene['title']} (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: {scene.get('visualDescription', '')[:200]}
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, eduai_colors  # noqa: E402


class {class_name}(EduaiScene):
    """مشهد علمي: {scene['title']} — نطاق {domain}"""

    def construct(self):
        # TODO(manim-animator): نفّذ {scene.get('animationNotes', 'الآلية العلمية')[:160]}
        # القواعد: EduaiScene للثيم — لا ألوان خام — اتجاه النص {lang_key.upper()} حسب لغة الدرس
        # نص الشاشة المرجعي: {scene.get('onScreenText', {}).get(lang_key, '')[:80]}
        title = self.title("{scene['title']}")  # أدوات EduaiScene الحقيقية (eduai_style.py)
        self.play(Write(title))
        self.wait(1)
'''


def blender_stub(scene, chapter):
    domain = chapter_domain(chapter)
    frames = int(round(scene["duration"] * 30))
    return f'''# -*- coding: utf-8 -*-
"""
{scene['id']} — {scene['title']} (Blender 4.x headless)
نُولد آلياً بواسطة Unit 4 — عبّئه من مكتبة Unit 1 (engines/blender/library).
الوصف: {scene.get('visualDescription', '')[:200]}
"""
import os
import sys

BL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "blender")
sys.path.insert(0, BL_DIR)

import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    THEME, setup_camera, setup_three_point_lighting, set_world_background,
)

# TODO(blender-artist):
# 1) ابنِ الهندسة من مكتبة v2 — راجع engines/blender/library/LIBRARY.md
#    مثال: from library.organs import build_testis
#          asset = build_testis(with_cross_section=True, scale=1.2)
# 2) لا نصوص داخل 3D — التسميات طبقة Remotion
# 3) random.seed ثابت — نفس الرندر كل مرة

set_world_background()
setup_camera(location=(0, -5.5, 1.4), target=(0, 0, 0), focal_length=55)
setup_three_point_lighting()
'''


# --------------------------------------------------------------- المولد

SCAFFOLD_MARK = {
    "remotion": "TODO(motion-designer):",
    "manim": "TODO(manim-animator):",
    "blender": "TODO(blender-artist):",
}


def is_unfilled_scaffold(path, engine):
    """v3.6: ملف غائب أو ما يزال هيكلاً مولّداً (يحمل علامة TODO الخاصة بالمحرك)."""
    if not os.path.exists(path):
        return True
    try:
        with open(path, encoding="utf-8") as f:
            return SCAFFOLD_MARK[engine] in f.read()
    except OSError:
        return True


def scene_input_hash(scene, chapter, lang_key):
    """v3.6: بصمة SHA-256 لمصدر المشهد (كل الحقول ما عدا حالة المراجعة)
    + الفصل + لغة الدرس — أساس كاش المشاهد: تغيّر المصدر ⇒ تغيّر البصمة."""
    payload = json.dumps(
        {
            "scene": {k: v for k, v in scene.items() if k != "reviewStatus"},
            "chapter": chapter,
            "lang": lang_key,
        },
        ensure_ascii=False,
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def build_scene_json(scene, slug, entry_file, comp_id, class_name, components, icons, render_cmd, preview_cmd, input_hash=None):
    fps = 30
    d = {
        "$schema": "schemas/scene.schema.json",
        "sceneId": scene["id"],
        "lessonSlug": slug,
        "engine": scene["engine"],
        "title": scene["title"],
        "durationSeconds": scene["duration"],
        "durationFrames": int(round(scene["duration"] * fps)),
        "entryFile": entry_file,
        "previewCommand": preview_cmd,
        "renderCommand": render_cmd,
        "output": f"render/scenes/{scene['id']}.mp4",
        "assetsUsed": icons,
        "componentsUsed": components,
        "status": "draft",
        "notes": scene.get("rationale", ""),
        "inputHash": input_hash,
    }
    es = {}
    if scene["engine"] == "remotion":
        es["compositionId"] = comp_id
    elif scene["engine"] == "manim":
        es["sceneClass"] = class_name
    else:
        es["scriptFile"] = entry_file
    d["engineSpecific"] = es
    return d


def preview_md(scene, chapter, components, icons, voiceover_text, lang_key="ar", design=None):
    terms = ", ".join(scene.get("onScreenText", {}).get("terms", [])) or "—"
    ch_title = (chapter or {}).get("title", "بدون فصل")
    # v3.5: عناصر التصميم من design v2 (إن توفرت)
    plan_no, motifs, recette = plan_recipe(scene, design or {})
    design_row = ""
    design_section = ""
    if plan_no:
        motifs_txt = " · ".join(motifs) if motifs else "—"
        design_row = f"| اللوحة | {int(plan_no):02d} — عناصر التصميم: {motifs_txt} |\n"
        design_section = f"""
## التصميم (design v2 — اللوحة {int(plan_no):02d})
> عناصر: {motifs_txt}

{recette}
"""
    # v2.3: بند الاتجاه وقسم النص بحسب لغة الدرس
    dir_item = ("النص RTL ومحاذاته يمينية" if lang_key == "ar"
                else "النص LTR ومحاذاته يسارية/وسطية")
    terms_label = "المصطلحات الفرنسية" if lang_key in ("ar", "fr") else "Terms"
    return f"""# {scene['id']} — {scene['title']}

| الحقل | القيمة |
|---|---|
| النوع | {scene.get('type', '')} |
| المحرك | {scene['engine']} |
| الفصل | {ch_title} |
| لغة الدرس | {lang_key} |
| المدة | {scene['duration']} ث ({int(round(scene['duration'] * 30))} إطاراً) |
| الانتقال | {scene.get('transitions', {}).get('in', 'fade')} ← في / {scene.get('transitions', {}).get('out', 'fade')} ← خارج |
{design_row}
## الوصف البصري
{scene.get('visualDescription', '')}
{design_section}
## ملاحظات الحركة
{scene.get('animationNotes', '')}

## النص على الشاشة
> {scene.get('onScreenText', {}).get(lang_key, '')}

{terms_label}: {terms}

## التعليق الصوتي
> {voiceover_text}

## العناصر
- مكوّنات: {', '.join(components) or '—'}
- أيقونات: {', '.join(icons) or '—'}

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] {dir_item}
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
"""


def main():
    ap = argparse.ArgumentParser(description="مولد المشاهد EDUAI v2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--only", default=None, help="مشاهد محددة S01,S06")
    ap.add_argument("--force", action="store_true", help="استبدل مجلدات موجودة")
    ap.add_argument("--changed-only", action="store_true",
                    help="عالج فقط المشاهد الجديدة أو التي تغيّر مصدرها (inputHash)")
    ap.add_argument("--dry-run", action="store_true", help="اعرض الخطة دون كتابة")
    ap.add_argument("--no-register", action="store_true",
                    help="لا تسجل تركيبات Remotion في السجل المركزي")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log(f"خطأ: {sb_path} غير موجود")
        sys.exit(1)

    sb = load_json(sb_path)
    chapters = {c["id"]: c for c in sb.get("chapters", [])}
    # v3.5: لغة الدرس واتجاهها + لغة التصميم design v2 (affiches de référence)
    design = load_design()
    if design:
        log(f"design v2: {design.get('version', '?')} — {len(design.get('motifs', []))} motifs chargés")
    # v2.3: لغة الدرس واتجاهه — تمرر لكل القوالب المولدة
    lang_key = resolve_lang(sb)
    preset = lang_preset(lang_key)
    log(f"اللغة: {lang_key} ({preset['label']}) — الاتجاه {preset['direction']}")

    # بوابة الموافقة — v3.6: تُطبَّق على نطاق العمل فقط (--only يقيّدها)
    only = set(args.only.split(",")) if args.only else None
    scope = [s for s in sb["scenes"] if not only or s["id"] in only]
    unapproved = [s["id"] for s in scope if s.get("reviewStatus") != "approved"]
    if unapproved:
        log(f"ممنوع: مشاهد بلا موافقة بعد: {', '.join(unapproved)} — اطلب موافقة المستخدم أولاً")
        sys.exit(1)
    used_types = {}
    created = skipped = 0
    register_lines = []

    for scene in sb["scenes"]:
        sid = scene["id"]
        if only and sid not in only:
            continue

        t = kebab(scene.get("type", "scene"))
        used_types[t] = used_types.get(t, 0) + 1
        folder_name = f"{sid}-{t}" if used_types[t] == 1 else f"{sid}-{t}{used_types[t]}"
        sdir = os.path.join(lesson_dir, "scenes", folder_name)
        chapter = chapters.get(scene.get("chapter"))
        input_hash = scene_input_hash(scene, chapter, lang_key)

        if args.changed_only:
            sj_path = os.path.join(sdir, "scene.json")
            if (os.path.exists(sj_path) and not args.force
                    and load_json(sj_path).get("inputHash") == input_hash):
                log(f"  {sid}: المصدر بلا تغيير (inputHash مطابق) — تخطٍ")
                skipped += 1
                continue
        elif os.path.exists(sdir) and not args.force:
            log(f"  {sid}: موجود مسبقاً — تخطٍ (--force للاستبدال أو --changed-only للمتغير حصراً)")
            skipped += 1
            continue
        components = [a["ref"] for a in scene.get("assets", []) if a.get("type") == "component"]
        icons = [a["ref"] for a in scene.get("assets", []) if a.get("type") == "icon"]
        voiceover_text = (scene.get("voiceover") or {}).get(lang_key, "")

        engine = scene["engine"]
        comp_id = f"{sid}_{t.replace('-', '_')}"
        comp_name = pascal(f"{sid} {t}")
        meta_name = f"{sid.upper()}_{t.upper().replace('-', '_')}_META"
        class_name = f"{pascal(sid + ' ' + t)}Scene"

        if engine == "remotion":
            rel_out = f"../../output/{sb['slug']}/render/scenes/{sid}.mp4"
            render_cmd = (f"cd engines/remotion2d && npx remotion render src/index.tsx "
                          f"{comp_id} {rel_out} --codec=h264 --crf=18")
            preview_cmd = (f"cd engines/remotion2d && npx remotion render src/index.tsx "
                           f"{comp_id} {rel_out} --scale=0.5 --frames=0-90")
            # كود التركيبة يسكن داخل محرك Remotion (السجل المركزي) — entryFile
            # مسار نسبي من مجلد المشهد إليه ليمر فحص الوجود في validate.py
            entry_file = (f"../../../../engines/remotion2d/src/scenes/"
                          f"{sb['slug']}/{comp_id}.tsx")
        elif engine == "manim":
            entry_file = "scene.py"
            render_cmd = (f"manim -qh --format=mp4 --media_dir output/{sb['slug']}/render/media "
                          f"output/{sb['slug']}/scenes/{folder_name}/scene.py {class_name}")
            preview_cmd = (f"manim -ql --media_dir output/{sb['slug']}/render/media "
                           f"output/{sb['slug']}/scenes/{folder_name}/scene.py {class_name}")
        else:
            entry_file = "scene.py"
            frames = int(round(scene["duration"] * 30))
            render_cmd = (f"blender --background --python output/{sb['slug']}/scenes/{folder_name}/scene.py "
                          f"-- --output output/{sb['slug']}/render/scenes/{sid}.mp4 --frames 0-{frames}")
            preview_cmd = (f"blender --background --python output/{sb['slug']}/scenes/{folder_name}/scene.py "
                           f"-- --output output/{sb['slug']}/scenes/{folder_name}/preview.mp4 --frames 0-60")

        log(f"  {sid} [{engine}] → scenes/{folder_name}/"
            + (f" + تسجيل {comp_id}" if engine == "remotion" else ""))

        if args.dry_run:
            created += 1
            continue

        os.makedirs(sdir, exist_ok=True)
        scene_json = build_scene_json(scene, sb["slug"], entry_file, comp_id,
                                      class_name, components, icons, render_cmd, preview_cmd,
                                      input_hash=input_hash)
        with open(os.path.join(sdir, "scene.json"), "w", encoding="utf-8") as f:
            json.dump(scene_json, f, ensure_ascii=False, indent=2)

        with open(os.path.join(sdir, "preview.md"), "w", encoding="utf-8") as f:
            f.write(preview_md(scene, chapter, components, icons, voiceover_text, lang_key, design))

        if engine == "remotion":
            stub = remotion_stub(scene, chapter, comp_id, comp_name, meta_name,
                                 components, icons, lang_key, preset["direction"], design)
            stub_dir = os.path.join(ROOT, "engines", "remotion2d", "src", "scenes", sb["slug"])
            os.makedirs(stub_dir, exist_ok=True)
            stub_path = os.path.join(stub_dir, f"{comp_id}.tsx")
            if is_unfilled_scaffold(stub_path, "remotion") or args.force:
                with open(stub_path, "w", encoding="utf-8") as f:
                    f.write(stub)
            else:
                log(f"  {sid}: كود Remotion مُعبأ مسبقاً — لم يُمَس (راجعه يدوياً إن تغيّر المصدر)")
            register_lines.append(
                f'import {{ {comp_name}, {meta_name} }} from "./{sb["slug"]}/{comp_id}";\n'
                f"SCENES.push({meta_name});\n")
        else:
            stub = manim_stub(scene, class_name, chapter, lang_key) if engine == "manim" else blender_stub(scene, chapter)
            scene_py = os.path.join(sdir, "scene.py")
            if is_unfilled_scaffold(scene_py, engine) or args.force:
                with open(scene_py, "w", encoding="utf-8") as f:
                    f.write(stub)
            else:
                log(f"  {sid}: scene.py مُعبأ مسبقاً — لم يُمَس (راجعه يدوياً إن تغيّر المصدر)")

        created += 1

    # تسجيل تركيبات Remotion في السجل المركزي
    if register_lines and not args.no_register and not args.dry_run and os.path.exists(SCENES_INDEX):
        with open(SCENES_INDEX, encoding="utf-8") as f:
            current = f.read()
        new_lines = []
        for line_pair in register_lines:
            marker = line_pair.split("\n")[0]
            if marker.split("from")[0].strip() in current:
                continue  # مسجل مسبقاً
            new_lines.append(line_pair)
        if new_lines:
            with open(SCENES_INDEX, "a", encoding="utf-8") as f:
                f.write("\n// --- مشاهد مولدة آلياً (Unit 4) ---\n" + "\n".join(new_lines))
            log(f"سُجل {len(new_lines)} تركيبة في src/scenes/index.ts")

    mode = "عرض" if args.dry_run else "تنفيذ"
    log(f"{mode}: {created} مشهد، {skipped} متخطى")
    if not args.dry_run and created:
        log(f"الخطوة التالية: python scripts/validate.py --all ثم /build-scene للتعبة الإبداعية")


if __name__ == "__main__":
    main()
