#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v3.9 — محرك التدقيق العميق (Deep Audit Engine).

يجمع مؤشرات أداء الاستوديو الفعلية ليكشف الوكيل العميق (deep-agent) أين
يحسّن — البيانات لا الانطباعات. لا يعدّل شيئاً: دوره القياس والتقرير.

الفحوص:
  1. الحراس: validate.py --all · brand_check.py --strict · library.py validate
  2. الجرد: بنّاؤو U1 · مكوّنات U2 · قوالب Manim · أيقونات · فصول المنهاج
  3. المكتبة (U7): byType/byStatus · الأصول draft المتقادمة · الفصول
     غير المغطاة · الأصول بلا reuseFor
  4. الدروس (output/ + examples/): المراحل المكتملة والفجوات لكل درس
  5. وحدة الموديل: كل سطر model: في الوكلاء يطابق opencode.json (سياسة
     v3.9: موديل واحد موحّد للجميع) · أسماء وكلاء بلا تعليمات أو العكس
  6. بوابة Remotion: إن توفر node_modules → npm run verify، وإلا تُذكر كفجوة

الاستعمال (من جذر الاستوديو):
    python scripts/deep_audit.py                # تقرير كامل
    python scripts/deep_audit.py --json        # JSON فقط (للأدوات)

النواتج:
    output/deep-audit/report-<YYYYMMDD-HHMM>.md   تقرير قابل للقراءة
    exit 0 دائماً (الفشل ناتج تقرير لا خطأ تشغيل) إلا مع --strict
    (exit 1 إن وجدت فجوة عالية الخطورة — للاستعمال في دورات آلية)
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

REASON = re.compile(r"\(([^)]+)\)")  # أرقام داخل أقواس

# ------------------------------------------------------------------ أدوات

def _npm_exe() -> str | None:
    """résout l'exécutable npm (npm.cmd sous Windows) via shutil.which."""
    for name in ("npm", "npm.cmd", "npm.exe"):
        path = shutil.which(name)
        if path:
            return path
    return None


def run(cmd: list[str], timeout: int = 180, cwd: str | None = None) -> tuple[int, str]:
    workdir = cwd if cwd is not None else str(ROOT)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                            cwd=workdir, encoding="utf-8", errors="replace")
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except (subprocess.TimeoutExpired, FileNotFoundError) as exc:
        return 127, str(exc)


def findings_add(findings: list[dict], severity: str, area: str, title: str,
                 evidence: str, suggestion: str) -> None:
    findings.append({"severity": severity, "area": area, "title": title,
                     "evidence": evidence, "suggestion": suggestion})


SEV_ORDER = {"high": 0, "medium": 1, "low": 2}

# ------------------------------------------------------------------ الفحوص

def check_guards(findings: list[dict]) -> dict:
    out = {}
    rc, txt = run([sys.executable, "scripts/validate.py", "--all"])
    out["validate_all"] = "PASS" if rc == 0 else "FAIL"
    fails = [l.strip() for l in txt.splitlines() if l.strip().startswith("FAIL") and not l.strip().startswith("FAIL:")]
    if rc != 0:
        findings_add(findings, "high", "guards", "validate.py --all يفشل",
                     f"{len(fails)} ملفاً فشل — منها: {fails[:3]}",
                     "أصلح ملفات JSON الفاشلة قبل أي تحسين آخر (بوابة إلزامية)")

    rc, txt = run([sys.executable, "scripts/brand_check.py", "--strict"])
    out["brand_check"] = "PASS" if rc == 0 else "FAIL"
    if rc != 0:
        bad = [l.strip() for l in txt.splitlines() if l.startswith("✗")]
        findings_add(findings, "high", "guards", "brand_check يرصد خروجاً عن الهوية",
                     f"{len(bad)} خرقاً — منها: {bad[:3]}",
                     "أصلح الخروقات: الألوان من الثيم حصراً وقاعدة anti-slop v3.8")

    rc, txt = run([sys.executable, "scripts/library.py", "validate"])
    out["library_validate"] = "PASS" if rc == 0 else "FAIL"
    if rc != 0:
        bad = [l.strip() for l in txt.splitlines() if l.strip().startswith("✗")]
        findings_add(findings, "high", "library", "مطابقات مكتبة غير صالحة",
                     f"{len(bad)} خطأ — منها: {bad[:3]}",
                     "أصلح الحقول الناقصة في asset.json المعنية")
    return out


def check_inventory(findings: list[dict]) -> dict:
    inv = {}
    inv["u1_builders"] = sum(
        len(re.findall(r"^def build_", p.read_text(encoding="utf-8"), re.M))
        for p in (ROOT / "engines/blender/library").glob("*.py"))
    inv["u2_components"] = len(list((ROOT / "engines/remotion2d/src/components").glob("*.tsx")))
    inv["manim_templates"] = len(list((ROOT / "engines/manim/templates").glob("*.py")))
    inv["icons"] = len(list((ROOT / "assets/icons").glob("*.svg")))
    inv["scenes"] = len(list((ROOT / "engines/remotion2d/src/scenes").rglob("*.tsx")))

    lib_index = {}
    try:
        sys.path.insert(0, str(ROOT))
        from library import build_index  # scripts/library.py
        lib_index = build_index()
    except Exception as exc:  # pragma: no cover
        findings_add(findings, "medium", "library", "تعذر بناء فهرس المكتبة",
                     str(exc), "شغّل python scripts/library.py validate يدوياً")
        return inv

    inv["library_assets"] = lib_index["total"]
    by_status = lib_index["byStatus"]
    drafts = [a for a in lib_index["assets"] if a["status"] == "draft"]
    if by_status.get("draft", 0) > 0:
        findings_add(findings, "low", "library",
                     f"{by_status['draft']} أصلاً draft تنتظر بوابة المراجعة",
                     "، ".join(d["id"] for d in drafts[:5]) + ("…" if len(drafts) > 5 else ""),
                     "اعرضها على scientific-reviewer ثم رقّها validated بعد قراره")

    no_reuse = [a["id"] for a in lib_index["assets"] if not a["reuseFor"]]
    if no_reuse:
        findings_add(findings, "low", "library",
                     f"{len(no_reuse)} أصلاً بلا reuseFor",
                     "، ".join(no_reuse[:5]) + ("…" if len(no_reuse) > 5 else ""),
                     "أضف فيديوهات الإعادة المتوقعة أو علّل غيابها")

    # تغطية المنهاج — من مخرج curriculum.py coverage
    rc, txt = run([sys.executable, "scripts/curriculum.py", "coverage"])
    if rc == 0:
        m = re.search(r"(\d+)\s*/\s*(\d+)\s*chapters", txt)
        if m and int(m.group(1)) < int(m.group(2)):
            uncovered = [l.strip() for l in txt.splitlines()
                         if re.search(r"·\s*0[ /]2\s*أصول|—\s*0[ /]2", l)]
            findings_add(findings, "medium", "curriculum",
                         f"{m.group(2) - m.group(1)} فصلاً من المنهاج بلا أصول محقّقة",
                         f"تغطية {m.group(1)}/{m.group(2)}"
                         + (f" — منها: {uncovered[:3]}" if uncovered else ""),
                         "احصد أصولاً من الدروس القادمة لهذه الفصول")
    return inv


LESSON_STAGES = [
    ("lesson.json", "التحليل"),
    ("storyboard.json", "الستوري بورد"),
    ("scenes", "المشاهد"),
    ("voice/voice.json", "الصوت"),
    ("render/merged.mp4", "الدمج"),
    ("master", "الإتقان"),
    ("social/social-export.json", "المنصات"),
    ("reference.json", "المرجع الأكاديمي"),
]


def check_lessons(findings: list[dict]) -> list[dict]:
    rows = []
    for base in ("output", "examples"):
        basep = ROOT / base
        if not basep.is_dir():
            continue
        for lesson_dir in sorted(p for p in basep.iterdir() if p.is_dir()
                                 and (p / "lesson.json").exists()):
            stages = {}
            for marker, label in LESSON_STAGES:
                stages[label] = (lesson_dir / marker).exists()
            done = sum(stages.values())
            missing = [lbl for lbl, ok in stages.items() if not ok]
            rows.append({"base": base, "slug": lesson_dir.name, "done": done,
                         "missing": missing})
            if lesson_dir.parent.name == "output" and done >= 6 and missing:
                # درس شبه كامل بلا خطواته الأخيرة — فرصة إتمام واضحة
                pass
    return rows


def check_model_unification(findings: list[dict]) -> dict:
    out = {}
    try:
        main_model = json.loads((ROOT / "opencode.json").read_text(encoding="utf-8"))["model"]
    except Exception as exc:
        findings_add(findings, "high", "model", "opencode.json غير قابل للقراءة",
                     str(exc), "أصلح الملف يدوياً ثم أعد التدقيق")
        return out
    out["unified_model"] = main_model
    agents_dir = ROOT / ".opencode/agent"
    deviations, referenced = [], set()
    for f in sorted(agents_dir.glob("*.md")):
        name = f.stem
        referenced.add(name)
        m = re.search(r"^model:\s*(\S+)", f.read_text(encoding="utf-8"), re.M)
        if not m:
            deviations.append(f"{name} (بلا سطر model)")
        elif m.group(1) != main_model:
            deviations.append(f"{name} → {m.group(1)}")
    out["agents"] = len(referenced)
    if deviations:
        findings_add(findings, "high", "model",
                     "الوكلاء ليسوا كلهم على الموديل الموحّد (سياسة v3.9)",
                     "، ".join(deviations[:6]),
                     f"وحّد إلى {main_model} أو شغّل scripts/switch-provider.sh")

    # أسماء في AGENTS.md ليست لها ملفات تعريف — التدقيق الذاتي للتوثيق
    agents_md = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    m = re.search(r"الوكلاء \(أداة task\):([^\n]+)", agents_md)
    if m:
        listed = re.findall(r"[a-z][a-z-]+[a-z]", m.group(1))
        listed = {a for a in listed if "-" in a and a not in ("task",)}
        missing = sorted(listed - referenced)
        if missing:
            findings_add(findings, "medium", "agents",
                         "وكلاء مذكورون في AGENTS.md بلا ملف تعريف",
                         "، ".join(missing),
                         "أنشئ .opencode/agent/<اسم>.md أو صحح القائمة")
    return out


def check_remotion_gate(findings: list[dict]) -> dict:
    out = {"verify": "skip"}
    nm = ROOT / "engines/remotion2d/node_modules"
    mjs = ROOT / "engines/remotion2d/scripts/eduai-verify.mjs"
    if nm.is_dir() and mjs.is_file():
        npm = _npm_exe()
        if npm is None:
            out["verify"] = "FAIL"
            findings_add(findings, "high", "remotion", "بوابة eduai-verify غير قابلة للتشغيل",
                         "ملفّف npm غير مضاف إلى PATH (shutil.which لم يعثر على npm / npm.cmd)",
                         "ثبّت Node.js/npm ثم أعد التدقيق من جذر الاستوديو")
            return out
        rc, txt = run([npm, "run", "verify"], timeout=300,
                      cwd=str(ROOT / "engines/remotion2d"))
        out["verify"] = "PASS" if rc == 0 else "FAIL"
        if rc != 0:
            bad = [l.strip() for l in txt.splitlines()
                   if "[FAIL]" in l or "error TS" in l][:3]
            evidence = "؛ ".join(bad) if bad else "راجع مخرجات npm run verify"
            findings_add(findings, "high", "remotion", "بوابة eduai-verify فاشلة",
                         evidence,
                         "راجع المخرجات أعلاه وأصلح القواعد غير السالمة قبل أي بناء مشاهد")
    else:
        findings_add(findings, "low", "remotion",
                     "بوابة Remotion غير قابلة للتشغيل (node_modules غائب)",
                     f"node_modules موجود: {nm.is_dir()}",
                     "نفّذ cd engines/remotion2d && npm install ثم أعد التدقيق")
    return out


# ------------------------------------------------------------------ التقرير

SEV_AR = {"high": "عالٍ", "medium": "متوسط", "low": "منخفض"}


def render_report(when: str, guards: dict, inv: dict, lessons: list[dict],
                  models: dict, verify: dict, findings: list[dict]) -> str:
    L = []
    L.append(f"# تقرير التدقيق العميق — {when}")
    L.append("")
    L.append("> مولّد آلياً بـ `scripts/deep_audit.py` — مدخل الوكيل العميق (deep-agent).")
    L.append("> لا يعدّل هذا المحرك شيئاً؛ التحسين قرار دورة /deep-improve.")
    L.append("")
    L.append("## 1) الحراس")
    L.append("")
    L.append("| الحارس | الحالة |")
    L.append("|---|---|")
    for k, v in guards.items():
        L.append(f"| {k} | {v} |")
    L.append(f"| eduai-verify (Remotion) | {verify.get('verify', '—')} |")
    L.append("")
    L.append("## 2) الجرد")
    L.append("")
    L.append("| المؤشر | القيمة |")
    L.append("|---|---|")
    for k, v in inv.items():
        L.append(f"| {k} | {v} |")
    L.append("")
    L.append("## 3) الموديل الموحّد (سياسة v3.9)")
    L.append("")
    L.append(f"- الموديل الموحّد: `{models.get('unified_model', '؟')}`")
    L.append(f"- الوكلاء: {models.get('agents', 0)} ملف تعريف — كلهم على الموديل نفسه"
             if not any(f["area"] == "model" for f in findings)
             else f"- الوكلاء: {models.get('agents', 0)} ملف — **انحرافات مرصودة أدناه**")
    L.append("")
    L.append("## 4) الدروس (output/ + examples/)")
    L.append("")
    if lessons:
        L.append("| الدرس | المراحل المنجزة | الفجوات |")
        L.append("|---|---|---|")
        for r in lessons:
            gap = "، ".join(r["missing"]) if r["missing"] else "—"
            L.append(f"| {r['base']}/{r['slug']} | {r['done']}/{len(LESSON_STAGES)} | {gap} |")
    else:
        L.append("لا دروس في output/ — أمثلة المرجع في examples/ فقط.")
    L.append("")
    L.append("## 5) الملاحظات مرتبة بالخطورة")
    L.append("")
    if findings:
        L.append("| # | الخطورة | المحور | الملاحظة | الدليل | التحسين المقترح |")
        L.append("|---|---|---|---|---|---|")
        for i, f in enumerate(sorted(findings, key=lambda x: SEV_ORDER[x["severity"]]), 1):
            L.append(f"| {i} | {SEV_AR[f['severity']]} | {f['area']} | {f['title']} "
                     f"| {f['evidence'][:110]} | {f['suggestion']} |")
    else:
        L.append("لا ملاحظات — الاستوديو بأفضل حالة مرصودة.")
    L.append("")
    L.append("---")
    hi = sum(1 for f in findings if f["severity"] == "high")
    L.append(f"الخلاصة: {len(findings)} ملاحظة ({hi} عالية الخطورة) — "
             "افتح `docs/DEEP-BACKLOG.md` وسجّل المرشح للتحسين قبل التنفيذ.")
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="محرك التدقيق العميق للاستوديو")
    ap.add_argument("--json", action="store_true", help="إخراج JSON بدل التقرير")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 إن وُجدت ملاحظة عالية الخطورة")
    args = ap.parse_args()

    findings: list[dict] = []
    guards = check_guards(findings)
    inv = check_inventory(findings)
    lessons = check_lessons(findings)
    models = check_model_unification(findings)
    verify = check_remotion_gate(findings)

    when = datetime.now().strftime("%Y-%m-%d %H:%M")
    outdir = ROOT / "output" / "deep-audit"
    outdir.mkdir(parents=True, exist_ok=True)
    report_path = outdir / f"report-{datetime.now().strftime('%Y%m%d-%H%M')}.md"

    if args.json:
        print(json.dumps({"when": when, "guards": guards, "inventory": inv,
                          "lessons": lessons, "model": models, "verify": verify,
                          "findings": findings}, ensure_ascii=False, indent=2))
    else:
        report = render_report(when, guards, inv, lessons, models, verify, findings)
        report_path.write_text(report, encoding="utf-8")
        hi = sum(1 for f in findings if f["severity"] == "high")
        med = sum(1 for f in findings if f["severity"] == "medium")
        low = len(findings) - hi - med
        print(f"deep-audit ▸ التقرير: {report_path.relative_to(ROOT)}")
        print(f"  الملاحظات: {len(findings)} (عالٍ {hi} · متوسط {med} · منخفض {low})")
        for f in sorted(findings, key=lambda x: SEV_ORDER[x["severity"]])[:8]:
            print(f"  [{SEV_AR[f['severity']]}] {f['area']}: {f['title']}")

    if args.strict and any(f["severity"] == "high" for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
