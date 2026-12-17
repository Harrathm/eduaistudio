import json, os, glob
base = r"E:\eduai-motion-studio-v3.8.1\output\appareil-reproducteur-homme"
sb = json.load(open(base + r"\storyboard.json", encoding="utf-8"))
scenes_sb = {s["id"]: s for s in sb["scenes"]}
lf = json.load(open(base + r"\lesson.json", encoding="utf-8"))
fid = {f["id"] for f in lf["facts"]}
kt = {k["fr"] for k in lf["keyTerms"]}
print(f"STORYBOARD scenes: {len(scenes_sb)}, totalDuration={sb['totalDuration']}, lang={sb['voiceoverLanguage']}")
issues = []
for d in sorted(glob.glob(base + r"\scenes\*")):
    sid = os.path.basename(d).split("-")[0]
    sj = json.load(open(os.path.join(d, "scene.json"), encoding="utf-8"))
    sb_s = scenes_sb.get(sid)
    if not sb_s:
        issues.append((sid, "هندسة", "عالية", "مشهد في scenes/ غير موجود في الستوري بورد", "إزالة المشهد أو إضافته للستوري بورد"))
        continue
    if sj.get("sceneId") != sid:
        issues.append((sid, "هندسة", "متوسطة", f"sceneId في scene.json = {sj.get('sceneId')} غير متطابق مع مجلد {sid}", "توحيد sceneId"))
    if sj.get("engine") != sb_s["engine"]:
        issues.append((sid, "هندسة", "عالية", f"engine={sj.get('engine')} بينما الستوري بورد={sb_s['engine']}", "توافق المحرك"))
    dur = sj.get("durationSeconds")
    if abs((dur or 0) - sb_s["duration"]) > 0.05:
        issues.append((sid, "توقيت", "عالية", f"durationSeconds={dur} في scène بينما الستوري بورد={sb_s['duration']}", "مزامنة المدة"))
    for f in sj.get("factsUsed", []):
        if f not in fid:
            issues.append((sid, "دقة علمية", "عالية", f"fact {f} غير موجودة في lesson.json facts", "إزالة fact أو إضافتها"))
    for t in sj.get("onScreenText", {}).get("terms", []):
        if t not in kt:
            issues.append((sid, "لغة", "منخفضة", f"term '{t}' غير موجود في keyTerms", "إضافته إلى keyTerms أو التحقق من المصطلح"))
print("--- cross-check results ---")
if issues:
    for it in issues:
        print(" | ".join(map(str, it)))
else:
    print("لا مشاكل في المقارنة المتقاطعة scene.json <-> storyboard.json")
