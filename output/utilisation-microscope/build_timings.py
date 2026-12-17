#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مصدر التوقيت الوحيد لدرس «استعمال المجهر الضوئي» — يبني:
    engines/remotion2d/src/scenes/utilisation-microscope/timings.json
من storyboard.json (بدايات المشاهد ومددها) وvoice/voice.json (توقيتات الكلمات).

المشاهد كلها تقرأ هذا الملف عبر timing.ts، فعند أي تغيير في الستوري بورد أو في
الصوت (تقديرياً كان أو مقاساً) يكفي إعادة التشغيل لتُعاد معايرة الدرس كله:

    python output/utilisation-microscope/build_timings.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "engines", "remotion2d", "src", "scenes",
                   "utilisation-microscope", "timings.json")

# التوزيع التقديري الاحتياطي هو نفسه الذي يستعمله sync.py — بلا تكرار للمنطق
sys.path.insert(0, os.path.join(ROOT, "engines", "voice"))
from sync import distribute, tokenize  # noqa: E402


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    sb = load(os.path.join(HERE, "storyboard.json"))
    fps = sb["fps"]
    lang_key = sb.get("voiceoverLanguage", "ar")
    voice_path = os.path.join(HERE, "voice", "voice.json")
    voice = load(voice_path) if os.path.exists(voice_path) else {"scenes": []}
    by_id = {e.get("sceneId"): e for e in voice.get("scenes", [])}

    scenes, sources = {}, set()
    for s in sb["scenes"]:
        sid = s["id"]
        entry = by_id.get(sid) or {}
        words = entry.get("words") or []
        if words:
            sources.add(f"voice.json:{entry.get('syncMethod', '?')}")
        else:
            # احتياط عند غياب البيان: معادلة الاستوديو (130 كلمة/د للعربية)
            text = (s.get("voiceover") or {}).get(lang_key, "")
            words = distribute(tokenize(text), s["duration"], 1.5)
            sources.add("estimate")
        scenes[sid] = {
            "start": s["start"], "duration": s["duration"],
            "frames": round(s["duration"] * fps), "words": words,
        }

    total_frames = sum(v["frames"] for v in scenes.values())
    expected = round(sb["totalDuration"] * fps)
    if total_frames != expected:
        sys.exit(f"خطأ: مجموع إطارات المشاهد {total_frames} ≠ totalDuration×fps {expected}")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"fps": fps, "source": sorted(sources), "scenes": scenes},
                  f, ensure_ascii=False, separators=(",", ":"))
    print(f"timings.json: {len(scenes)} مشهد، {total_frames} إطار "
          f"({total_frames / fps:.1f} ث) — المصدر: {', '.join(sorted(sources))}")


if __name__ == "__main__":
    main()
