#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — Unit 5ج: جالب المؤثرات الحرة (CC0 SFX Fetcher)
===========================================================================
ينزّل مؤثرات حقيقية برخص CC0/ملكية عامة من Openverse وWikimedia Commons
لمشاهد درسك — بلا أي مفاتيح API — ويهيئها (قص الصمت، تلاشي الحواف،
48kHz) ثم يسجل كل ترخيص في sfx/cache/licenses.json للتوثيق.

يقرأ نفس sfx_events.json الذي يستهلكه sfx.py: كل حدث فيه حقل "query"
إنجليزي قصير (2-4 كلمات مثل "water drop" أو "clock tick") يُستعمل للبحث؛
والأحداث بلا query أو في القائمة الإجرائية تبقى توليداً محلياً.

الاستعمال من جذر المشروع:
    python engines/mastering/fetch_sfx.py output/<slug>
    python engines/mastering/fetch_sfx.py output/<slug> --events autre.json

النواتج في output/<slug>/sfx/cache/:
    <slug>.wav          المؤثر جاهزاً (يجده sfx.py تلقائياً)
    licenses.json       سجل المصدر/الترخيص/الرابط لكل ملف (للأرشيف القانوني)

سياسة الاستوديو: لا يُرفع للقناة أي صوت بلا ترخيص واضح — وهذا السجل
هو إثباتك. الفشل في التنزيل ≠ خطأ: يبقى التوليد الإجرائي البديل الآمن.

(مستوحى من fetch_sfx.py في wezz-2d-story — نفس مصادر البحث وسياسة
التراخيص الصارمة، مكيفاً لمسارات EDUAI.)
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
try:
    from ffmpeg_util import FFMPEG, FFPROBE
except ImportError:
    FFMPEG, FFPROBE = "ffmpeg", "ffprobe"

UA = "EDUAI-Motion-Studio/2.2 (CC0-PublicDomain-Audio-Fetcher)"
SAFE_LIC_RE = re.compile(r"^(cc0(\b|[^a-z])|public\s*domain|pd($|[\s\-/])|pdm\b)",
                         re.I)
# عناوين غير صالحة كمؤثرات: كلام/محاضرات/موسيقى كلاسيكية طويلة
BAD_TITLE_RE = re.compile(
    r"(speech|spoken|pronunciation|anthem|symphony|sonata|concerto|"
    r"wikipedia|interview|lecture|podcast|singing|voice)", re.I)
PROCEDURAL_ONLY = {"marimba_step", "warm_bloom", "sub_drop",
                   "tension_swell", "shimmer"}


def log(msg):
    print(f"fetch ▸ {msg}")


def http_json(url, timeout=8):
    req = urllib.request.Request(
        url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "ignore"))


def download_file(url, dst, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r, open(dst, "wb") as f:
        total = 0
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            total += len(chunk)
            if total > 18 * 1024 * 1024:  # سقف 18MB
                raise ValueError("file too large")
            f.write(chunk)


def probe_dur(path):
    out = subprocess.check_output(
        [FFPROBE, "-v", "error", "-select_streams", "a:0",
         "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True, stderr=subprocess.DEVNULL).strip()
    return float(out)


def search_openverse(query):
    params = urllib.parse.urlencode(
        {"q": query, "license": "cc0,pdm", "page_size": 10})
    data = http_json(f"https://api.openverse.org/v1/audio/?{params}")
    cands = []
    for it in data.get("results", []):
        lic = (it.get("license") or "").lower()
        if lic not in ("cc0", "pdm"):
            continue
        title = it.get("title") or ""
        if BAD_TITLE_RE.search(title):
            continue
        dur = (it.get("duration") or 0) / 1000.0
        if dur and (dur < 0.12 or dur > 22.0):
            continue
        if it.get("url"):
            cands.append({"url": it["url"], "title": title,
                          "license": lic.upper(), "source": "openverse",
                          "page": it.get("foreign_landing_url") or it["url"]})
    return cands


def search_wikimedia(query):
    params = urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrnamespace": 6,
        "gsrsearch": f"{query} filetype:audio", "gsrlimit": 12,
        "prop": "imageinfo", "iiprop": "url|mime|extmetadata|size",
        "format": "json"})
    data = http_json(f"https://commons.wikimedia.org/w/api.php?{params}")
    pages = (data.get("query") or {}).get("pages") or {}
    cands = []
    for pg in pages.values():
        title = pg.get("title") or ""
        if BAD_TITLE_RE.search(title):
            continue
        infos = pg.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = (info.get("mime") or "").lower()
        if not (mime.startswith("audio/") or mime == "application/ogg"):
            continue
        meta = info.get("extmetadata") or {}
        lic_short = re.sub(r"<[^>]+>", "",
                           (meta.get("LicenseShortName") or {}).get("value", "")).strip()
        if not SAFE_LIC_RE.search(lic_short):
            continue
        if info.get("url"):
            cands.append({"url": info["url"], "title": title,
                          "license": lic_short, "source": "wikimedia",
                          "page": info.get("descriptionurl") or info["url"]})
    return cands


def clean_and_save(raw_path, out_wav):
    """توحيد المؤثر: قص الصمت الأمامي، سقف 2.2 ث، تلاشي حواف 16ms، 48kHz."""
    dur = probe_dur(raw_path)
    if dur < 0.08 or dur > 30.0:
        raise ValueError(f"مدة غير مناسبة: {dur:.2f}s")
    max_d = 2.2
    tmp1 = raw_path + ".trim.wav"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", raw_path,
                    "-ac", "2", "-ar", "48000",
                    "-af", "silenceremove=start_periods=1:"
                           "start_threshold=-42dB:start_silence=0.01,"
                           f"atrim=0:{max_d}", tmp1], check=True)
    d2 = probe_dur(tmp1)
    if d2 < 0.06:
        os.remove(tmp1)
        raise ValueError("ملف فارغ بعد قص الصمت")
    fo = min(0.16, d2 * 0.35)
    st = max(0.0, d2 - fo)
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", tmp1,
                    "-ac", "2", "-ar", "48000",
                    "-af", f"highpass=f=45,afade=t=in:st=0:d=0.008,"
                           f"afade=t=out:st={st:.3f}:d={fo:.3f}", out_wav],
                   check=True)
    os.remove(tmp1)
    return probe_dur(out_wav)


def fetch_one(slug, query, cache_dir, licenses):
    slug = re.sub(r"[^a-z0-9_]+", "_", slug.lower()).strip("_")
    out_wav = os.path.join(cache_dir, f"{slug}.wav")
    if os.path.exists(out_wav) and os.path.getsize(out_wav) > 2048:
        return "cached"
    cands = []
    for fn in (search_openverse, search_wikimedia):
        try:
            cands.extend(fn(query))
        except Exception:
            pass  # أوفلاين → إجرائي
    for c in cands[:6]:
        fd, tmp = tempfile.mkstemp(suffix=".audio")
        os.close(fd)
        try:
            download_file(c["url"], tmp)
            final_d = clean_and_save(tmp, out_wav)
            licenses[slug] = {
                "source": c["source"], "title": c["title"],
                "license": c["license"], "url": c["page"], "query": query,
                "duration_s": round(final_d, 2),
                "fetched_at": datetime.datetime.now().isoformat(
                    timespec="seconds"),
            }
            return f"fetched:{c['source']} ({c['license']}, {final_d:.2f}s)"
        except Exception:
            if os.path.exists(out_wav):
                os.remove(out_wav)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
    return "fallback-procedural"


def main():
    ap = argparse.ArgumentParser(description="جالب المؤثرات الحرة EDUAI v2.2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--events", default=None,
                    help="مسار sfx_events.json (الافتراضي <الدرس>/sfx_events.json)")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) \
        else os.path.join(ROOT, args.lesson_dir)
    events_path = args.events or os.path.join(lesson_dir, "sfx_events.json")
    if not os.path.exists(events_path):
        log(f"لا يوجد {os.path.relpath(events_path, ROOT)}")
        log('أنشئه أولاً: [{"t": 2.1, "type": "pop", "query": "water drop"}, ...]')
        sys.exit(0)

    cache_dir = os.path.join(lesson_dir, "sfx", "cache")
    os.makedirs(cache_dir, exist_ok=True)
    lic_path = os.path.join(cache_dir, "licenses.json")
    licenses = json.load(open(lic_path, encoding="utf-8")) \
        if os.path.exists(lic_path) else {}

    events = json.load(open(events_path, encoding="utf-8"))
    seen, n_query = {}, 0
    for ev in events:
        kind = str(ev.get("type", "")).strip().lower()
        query = str(ev.get("query", "")).strip()
        if not kind or kind in seen or kind in PROCEDURAL_ONLY or not query:
            continue
        seen[kind] = fetch_one(kind, query, cache_dir, licenses)
        n_query += 1

    with open(lic_path, "w", encoding="utf-8") as f:
        json.dump(licenses, f, indent=2, ensure_ascii=False)
    for k, st in seen.items():
        log(f"  {k}: {st}")
    if n_query:
        log(f"سجل التراخيص: {os.path.relpath(lic_path, ROOT)}")
        log("ثم ولّد السرير: python engines/mastering/sfx.py "
            + os.path.relpath(lesson_dir, ROOT))


if __name__ == "__main__":
    main()
