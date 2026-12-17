import json, os, glob
base = r"E:\eduai-motion-studio-v3.8.1\output\appareil-reproducteur-homme"
sb = json.load(open(base + r"\storyboard.json", encoding="utf-8"))
scenes_sb = {s["id"]: s for s in sb["scenes"]}
issues = []
for d in sorted(glob.glob(base + r"\scenes\*")):
    sid = os.path.basename(d).split("-")[0]
    sj = json.load(open(os.path.join(d, "scene.json"), encoding="utf-8"))
    sb_s = scenes_sb[sid]
    eng = sj["engine"]
    # entry file existence
    ef = sj.get("entryFile")
    if ef:
        if not os.path.exists(os.path.join(base, ef)):
            issues.append((sid, "هندسة", "عالية", f"entryFile غير موجود: {ef}", "إنشاء الملف أو تصحيح المسار"))
    elif eng in ("blender", "manim"):
        if not os.path.exists(os.path.join(d, "scene.py")):
            issues.append((sid, "هندسة", "عالية", f"لا scene.py في المشهد مع engine={eng}", "إضافة scene.py"))
    # onScreenText word count <= 12 per element
    ost = sj.get("onScreenText", {})
    for lang, txt in ost.items():
        if isinstance(txt, str):
            n = len(txt.split())
            if n > 12:
                issues.append((sid, "لغة/اتجاه", "متوسطة", f"onScreenText[{lang}]={n} كلمة (>12): {txt[:60]}", "تقصير النص إلى ≤12 كلمة"))
    # preview.md presence
    if not os.path.exists(os.path.join(d, "preview.md")):
        issues.append((sid, "هندسة", "متوسطة", "preview.md مفقود", "إضافةpreview.md"))
    # status values
    st = sj.get("status")
    if st not in ("draft", "previewed", "approved", "final"):
        issues.append((sid, "هندسة", "منخفضة", f"status غير معتاد: {st}", "توحيد القيمة"))
print(f"مشاهد مفحوصة: {len(scenes_sb)}")
if issues:
    for it in issues:
        print(" | ".join(map(str, it)))
else:
    print("جميع فحوصات البنية engineering ناجحة.")
