#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2.6 — U8 Curriculum Library CLI.

واجهة مكتبة المنهاج: list / info / validate / export / coverage
بلا اعتماديات خارجية — Python 3.9+.

أمثلة:
    python scripts/curriculum.py list
    python scripts/curriculum.py info t5-c3-deroulement-reponse-immunitaire
    python scripts/curriculum.py validate
    python scripts/curriculum.py export t1-c2-fonction-reproductrice-femme --to output/lecon-femme/
    python scripts/curriculum.py coverage
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def studio_root() -> Path:
    for p in Path(__file__).resolve().parents:
        if (p / "library" / "curriculum").is_dir() and (p / "engines").is_dir():
            return p
    raise SystemExit("[curriculum] root du studio introuvable (library/curriculum manquant)")


ROOT = studio_root()
CUR = ROOT / "library" / "curriculum"
CHAPTERS = CUR / "chapters"
PROGRAMME = CUR / "programme-4scs.json"

REQUIRED = ["$schema", "id", "lessonId", "slug", "theme", "chapter", "title",
            "durationTargetSec", "objectives", "questions", "prerequisites",
            "keyTerms", "concepts", "facts", "sections", "scenePlan", "quiz",
            "assets", "misconceptions"]


def load_chapters() -> list[dict]:
    out = []
    for p in sorted(CHAPTERS.glob("t*.json")):
        out.append(json.loads(p.read_text(encoding="utf-8")))
    return out


def asset_ids() -> set[str]:
    """معرّفات أصول U7 المسجلة (asset.json)."""
    ids = set()
    for p in (ROOT / "library").rglob("asset.json"):
        try:
            ids.add(json.loads(p.read_text(encoding="utf-8"))["id"])
        except (json.JSONDecodeError, KeyError):
            continue
    return ids


# ------------------------------------------------------------------ commandes

def cmd_list(args):
    prog = json.loads(PROGRAMME.read_text(encoding="utf-8"))
    print(f"{prog['curriculum']} — {prog['counts']['chapters']} chapitres / "
          f"{prog['counts']['themes']} thèmes\n")
    for th in prog["themes"]:
        print(f"{th['id'].upper()} · {th['title']['fr']} — {th['title']['ar']}")
        for ch in th["chapters"]:
            mins = ch["durationTargetSec"] // 60
            print(f"   {ch['id']:44s} p.{ch['pages']['start']}-{ch['pages']['end']:3d} "
                  f"~{mins} د · {len(ch['assetsRecommended']):2d} أصول · {ch['title']['fr']}")
        print()


def cmd_info(args):
    ch = next((c for c in load_chapters() if c["id"] == args.chapter), None)
    if not ch:
        raise SystemExit(f"[curriculum] فصل غير موجود: {args.chapter} — جرّب list")
    print(f"▣ {ch['id']}  ({ch['lessonId']})")
    print(f"  العنوان : {ch['title']['ar']} — {ch['title']['fr']}")
    print(f"  المحور  : {ch['theme']['id'].upper()} · الصفحات {ch['chapter']['pages']['start']}-{ch['chapter']['pages']['end']}"
          f" · المدة المستهدفة ~{ch['durationTargetSec'] // 60} دقيقة")
    print(f"  الأهداف :")
    for o in ch["objectives"]:
        print(f"    - {o}")
    if ch["questions"]:
        print(f"  أسئلة الانطلاق:")
        for q in ch["questions"]:
            print(f"    ؟ {q}")
    print(f"  المفردات: {len(ch['keyTerms'])} · الحقائق: {len(ch['facts'])} · "
          f"المشاهد: {len(ch['scenePlan'])} · أسئلة التقييم: {len(ch['quiz'])}")
    total = sum(s["durationSec"] for s in ch["scenePlan"])
    print(f"  مجموع المشاهد: {total:.0f}s (المستهدف {ch['durationTargetSec']}s)")
    print(f"  الأصول الموصى بها:")
    for a in ch["assets"]["recommended"]:
        print(f"    • {a}")
    print(f"  سطر التصدير: python scripts/curriculum.py export {ch['id']} --to output/<slug>/")
    return ch


def cmd_validate(args):
    errs, warnings = [], []
    ids = asset_ids()
    chapters = load_chapters()
    seen_ids = set()
    for ch in chapters:
        rel = f"chapters/{ch['id']}.json"
        for key in REQUIRED:
            if key not in ch:
                errs.append(f"{rel}: champ requis manquant « {key} »")
        if errs:
            continue
        if ch["id"] in seen_ids:
            errs.append(f"{rel}: id مكرر")
        seen_ids.add(ch["id"])
        if not ch["id"].startswith(ch["theme"]["id"] + "-"):
            errs.append(f"{rel}: id لا يطابق المحور {ch['theme']['id']}")
        if len(ch["keyTerms"]) < 3:
            errs.append(f"{rel}: keyTerms أقل من 3")
        for i, t in enumerate(ch["keyTerms"]):
            if not t.get("ar") or not t.get("fr") or len(t.get("definition", "")) < 10:
                errs.append(f"{rel}: keyTerms[{i}] ناقص")
        for i, s in enumerate(ch["scenePlan"]):
            if not (6 <= s["durationSec"] <= 90):
                errs.append(f"{rel}: scenePlan[{i}].durationSec خارج النطاق")
            for a in s.get("assets", []):
                if a not in ids:
                    errs.append(f"{rel}: scenePlan[{i}] يستدعي أصلاً غير مسجل: {a}")
        for a in ch["assets"]["recommended"]:
            if a not in ids:
                errs.append(f"{rel}: assets.recommended غير مسجل في U7: {a}")
        for i, q in enumerate(ch["quiz"]):
            if not (0 <= q["answer"] < len(q["options"])):
                errs.append(f"{rel}: quiz[{i}].answer خارج الخيارات")
        total = sum(s["durationSec"] for s in ch["scenePlan"])
        target = ch["durationTargetSec"]
        if not (0.6 * target <= total <= 1.6 * target):
            warnings.append(f"{rel}: مجموع المشاهد {total:.0f}s بعيد عن الهدف {target}s")
        # كل مفهوم يستدعي أصولاً مسجلة
        for c in ch["concepts"]:
            for a in c.get("assets", []):
                if a not in ids:
                    errs.append(f"{rel}: concept « {c['name']} » يستدعي أصلاً غير مسجل: {a}")

    # التغطية: كل أصل في الفصل يجب أن يُستعمل في مشهد أو مفهوم
    for ch in chapters:
        used = {a for s in ch["scenePlan"] for a in s.get("assets", [])}
        used |= {a for c in ch["concepts"] for a in c.get("assets", [])}
        for a in ch["assets"]["recommended"]:
            if a not in used:
                warnings.append(f"chapters/{ch['id']}.json: الأصل {a} موصى به لكنه غير مستعمل في أي مشهد/مفهوم")

    prog = json.loads(PROGRAMME.read_text(encoding="utf-8"))
    declared = {c["id"] for t in prog["themes"] for c in t["chapters"]}
    on_disk = {c["id"] for c in chapters}
    if declared != on_disk:
        errs.append(f"programme-4scs.json: عدم تطابق الفصول ({declared ^ on_disk})")

    for w in warnings:
        print(f"  ⚠ {w}")
    if errs:
        for e in errs:
            print(f"  ✗ {e}")
        raise SystemExit(f"\n[validate] {len(errs)} erreur(s) — corrigez puis relancez")
    print(f"[validate] {len(chapters)} chapitres + programme: TOUT OK "
          f"({len(warnings)} avertissement(s))")



# مطابقة تصنيف المفاهيم الغني (ملف الفصل) مع قوائم lesson.schema.json
LESSON_ENUMS = {
    "type": {"structure": "structure", "process": "process", "mechanism": "process",
             "regulation": "regulation", "cycle": "cycle", "reasoning": "comparison",
             "data": "process", "application": "function"},
    "domain": {"biology": "biology", "geology": "geology", "hormone": "hormone",
               "genetics": "genetics", "anatomy": "anatomy", "cell": "biology",
               "reproduction": "biology", "neuro": "biology", "muscle": "biology",
               "cardio": "biology", "immunite": "biology", "evolution": "biology",
               "sante": "biology", "computer_science": "computer_science"},
    "engine": {"blender": "blender", "remotion": "remotion", "manim": "manim",
               "hybrid": "remotion"},
}


def _lesson_concept(c: dict) -> dict:
    return {**c,
            "type": LESSON_ENUMS["type"].get(c["type"], c["type"]),
            "domain": LESSON_ENUMS["domain"].get(c["domain"], c["domain"]),
            "engineSuggestion": LESSON_ENUMS["engine"].get(c["engineSuggestion"], c["engineSuggestion"])}

def cmd_export(args):
    ch = next((c for c in load_chapters() if c["id"] == args.chapter), None)
    if not ch:
        raise SystemExit(f"[curriculum] فصل غير موجود: {args.chapter}")
    out = Path(args.to)
    if out.name != ch["slug"]:
        print(f"[export] تنبيه: يُفضَّل أن يكون المجلد باسم الـ slug — output/{ch['slug']}/")
    out.mkdir(parents=True, exist_ok=True)

    lesson = {
        "$schema": "schemas/lesson.schema.json",
        "id": ch["lessonId"],
        "slug": ch["slug"],
        "language": "ar",
        "title": ch["title"]["ar"],
        "titleFr": ch["title"]["fr"],
        "subject": "biology",
        "level": "4ème année secondaire — Sciences expérimentales",
        "country": "Tunisia",
        "curriculumChapter": {
            "id": ch["id"],
            "theme": ch["theme"]["title"]["fr"],
            "pages": ch["chapter"]["pages"],
        },
        "durationTarget": {"min": round(ch["durationTargetSec"] * 0.85),
                           "max": round(ch["durationTargetSec"] * 1.1)},
        "objectives": ch["objectives"],
        "prerequisites": ch["prerequisites"],
        "keyTerms": ch["keyTerms"],
        "concepts": [_lesson_concept(c) for c in ch["concepts"]],
        "facts": [{**f, "value": f.get("value") or "—", "unit": f.get("unit") or "—"}
                  for f in ch["facts"]],
        "sections": ch["sections"],
        "misconceptions": ch["misconceptions"],
        "references": [{"title": r, "source": "مكتبة المنهاج U8 — EDUAI Motion Studio"}
                       for r in ch["references"]] + [{
            "title": "خطة المشاهد والأصول وأسئلة التقييم",
            "source": "library/curriculum/chapters/%s.json (مكتبة المنهاج U8)" % ch["id"],
        }],
    }
    (out / "lesson.json").write_text(
        json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    brief = f"""# استمارة الدرس — {ch['title']['ar']} ({ch['title']['fr']})

> مُلأَت تلقائياً من مكتبة المنهاج U8 (فصل {ch['id']}) — راجعها ثم أكمل.

## 1) معلومات أساسية
- **عنوان الدرس (عربي)**: {ch['title']['ar']}
- **العنوان الرسمي (فرنسي)**: {ch['title']['fr']}
- **لغة الفيديو**: العربية (افتراضي)
- **المستوى**: 4ème Sciences Expérimentales
- **المدة المطلوبة**: ~{ch['durationTargetSec'] // 60} دقائق
- **المصدر**: الكتاب المدرسي ص {ch['chapter']['pages']['start']}-{ch['chapter']['pages']['end']}

## 2) الأهداف التعلمية
{chr(10).join('- ' + o for o in ch['objectives'])}

## 3) الأصول الجاهزة (U7)
{chr(10).join('- ' + a for a in ch['assets']['recommended'])}

## 4) خطة المشاهد ({len(ch['scenePlan'])} مشهداً)
{chr(10).join(f"- **{s['id']}** {s['title']} ({s['engine']}, {s['durationSec']:.0f}s)" for s in ch['scenePlan'])}

## 5) قيود
- [ ] يحتاج مشهد 3D حقيقي (Blender)؟ الأصول المذكورة أعلاه جاهزة
- [ ] تسجيل صوتي جاهز؟ لا — السكريبت أولاً (U3)
- ملاحظات: {len(ch['quiz'])} سؤال تقييم جاهز للاستعمال في المشهد الختامي أو الوصف
"""
    (out / "brief.md").write_text(brief, encoding="utf-8")
    print(f"[export] {out / 'lesson.json'}")
    print(f"[export] {out / 'brief.md'}")
    print(f"[export] المرحلة التالية: املأ voiceover ثم شغّل خط الإنتاج (راجع docs/USAGE-GUIDE.pdf)")


def cmd_coverage(args):
    chapters = load_chapters()
    ids = asset_ids()
    usage: dict[str, list[str]] = {}
    for ch in chapters:
        used = {a for s in ch["scenePlan"] for a in s.get("assets", [])}
        used |= {a for c in ch["concepts"] for a in c.get("assets", [])}
        for a in ch["assets"]["recommended"]:
            used.add(a)
        for a in used:
            usage.setdefault(a, []).append(ch["id"])
    used_all = set(usage)
    orphans = sorted(ids - used_all)
    print(f"تغطية الأصول: {len(used_all & ids)}/{len(ids)} أصلاً من U7 مستعمل في المنهاج\n")
    by_theme = {}
    for a, chs in sorted(usage.items()):
        themes = sorted({c.split("-")[0] for c in chs})
        by_theme.setdefault(",".join(themes), []).append(a)
    for th, assets in sorted(by_theme.items()):
        print(f"  {th:10s} → {len(assets):2d} أصول")
    if orphans:
        print(f"\n  أصول بلا فصل مرجعي حالياً ({len(orphans)}):")
        for a in orphans:
            print(f"    · {a}")
    per_ch = [(ch["id"], len(ch["assets"]["recommended"])) for ch in chapters]
    print(f"\nمتوسط الأصول لكل فصل: {sum(n for _, n in per_ch) / len(per_ch):.1f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="فهرس فصول البرنامج").set_defaults(func=cmd_list)

    p_info = sub.add_parser("info", help="بطاقة فصل")
    p_info.add_argument("chapter")
    p_info.set_defaults(func=cmd_info)

    sub.add_parser("validate", help="تحقق الفصول والبرنامج").set_defaults(func=cmd_validate)

    p_exp = sub.add_parser("export", help="تصدير فصل إلى مساحة درس (lesson.json + brief.md)")
    p_exp.add_argument("chapter")
    p_exp.add_argument("--to", required=True)
    p_exp.set_defaults(func=cmd_export)

    sub.add_parser("coverage", help="تغطية أصول U7 عبر الفصول").set_defaults(func=cmd_coverage)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
