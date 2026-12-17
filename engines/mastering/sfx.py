#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — Unit 5ب: محرك المؤثرات الصوتية (SFX Engine)
========================================================================
يولّد «سرير مؤثرات» كاملاً للدرس من ملف أحداث واحد (sfx_events.json) ثم
يمزجه master.py تلقائياً مع الصوت قبل الموسيقى والتطبيع.

مصدران للأصوات (بترتيب البحث):
  1) ملفات حقيقية: assets/sfx/<slug>.(mp3|wav|ogg) أو sfx/cache/<slug>.wav
     (نزّلها fetch_sfx.py من Openverse/Wikimedia برخص CC0/ملكية عامة)
  2) توليد إجرائي محلي بلا أي ملف: numpy + scipy مرشحات butter —
     أصوات «دافئة» غير قاسية مناسبة للفيديو التعليمي (لا صفارات مزعجة).

قواعد اللباقة (مستوحاة من wezz-2d-story build_audio.py):
  - نفس المؤثر لا يتكرر خلال 0.35 ث؛ وإن تكرر خلال 3 ث يخفت إلى 65%
  - تنويع طبقة خفي لكل ظهور (±3.5% معدل) فلا يبدو الصوت «مكرراً»
  - سقف لسرير المؤثرات 0.30 ذروة — الصوت البشري فوقه دائماً
  - خفوت نهائي 1 ث قبل نهاية الدرس

صيغة sfx_events.json (في جذر الدرس، مثل storyboard.json):
    [
      {"t": 2.1, "type": "pop", "vol": 0.22},
      {"t": 23.0, "type": "marimba_step", "pitch_step": 0, "vol": 0.18},
      {"t": 41.5, "type": "whoosh", "query": "soft air whoosh", "vol": 0.2}
    ]
  - t: الزمن المطلق بالثواني على خط الدرس الكامل
  - type: اسم المؤثر (انظر PRESETS أدناه)
  - vol: 0..1 (اختياري، 0.22 افتراضياً)
  - pitch_step: أنصاف نغمة +/- لسلم صاعد (marimba_step عند المعطيات)
  - query: وصف إنجليزي قصير ليبحث عنه fetch_sfx.py (اختياري)

المؤثرات الإجرائية المتاحة (مناسبة لـ SVT):
  whoosh انتقال | pop ظهور عنصر | tick عدّاد | pop_click زر
  chime_gentle بطاقة فصل | shimmer كشف معلومة | heartbeat قلب/دوران
  crack انقسام خلية | sub_drop هبوط تركيز | warm_bloom خلاصة
  marimba_step محطات معطيات | paper_flip تقليب صفحة | tension_swell تشويق
  soft_click تفاعل | keyboard_tap كتابة | air_whoosh حركة سائلة

الاستعمال من جذر المشروع:
    python engines/mastering/sfx.py output/<slug>
    python engines/mastering/sfx.py output/<slug> --events fichier.json
    python engines/mastering/sfx.py output/<slug> --dry-run   (قائمة بلا توليد)

التثبيت الاختياري: python -m pip install numpy scipy
(بدونهما يُطبع تنبيه ويُترك الخلط — لا شيء إلزامي)

الناتج: output/<slug>/master/sfx-bed.wav (48kHz ستيريو) — يمزجه master.py
"""
import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
try:
    from ffmpeg_util import FFMPEG  # v2.2: اكتشاف ذكي
except ImportError:
    FFMPEG = "ffmpeg"

SR = 48000

# المؤثرات الإجرائية فقط (لا تُطلب من الإنترنت حتى لو وُجد query)
PROCEDURAL_ONLY = {"marimba_step", "warm_bloom", "sub_drop",
                   "tension_swell", "shimmer"}


def log(msg):
    print(f"sfx ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_48k(path):
    """قراءة أي ملف صوتي إلى float32 ستيريو 48kHz عبر ffmpeg (موحد الأنابيب)."""
    raw = subprocess.check_output(
        [FFMPEG, "-v", "error", "-i", path, "-f", "f32le",
         "-acodec", "pcm_f32le", "-ac", "2", "-ar", str(SR), "pipe:1"])
    import numpy as np
    return np.frombuffer(raw, dtype="float32").reshape(-1, 2).copy()


def synth(kind, seed=42):
    """توليد إجرائي دافئ لمؤثر واحد — stereo عبر تكرار القناة."""
    import numpy as np
    from scipy.signal import butter, sosfiltfilt

    def lp(sig, hz, order=3):
        sos = butter(order, min(hz, SR * 0.45), btype="low", fs=SR, output="sos")
        return sosfiltfilt(sos, sig, axis=0).astype("float32")

    def bp(sig, lo, hi, order=2):
        sos = butter(order, [max(25, lo), min(hi, SR * 0.45)], btype="band",
                     fs=SR, output="sos")
        return sosfiltfilt(sos, sig, axis=0).astype("float32")

    R = np.random.default_rng(seed)
    k = kind.lower()

    if k in ("whoosh", "air_whoosh", "soft_swish"):
        d = 0.30
        t = np.linspace(0, d, int(SR * d), False)
        n = bp(R.normal(0, 1, len(t)), 180, 1900)
        sig = n * (np.sin(np.pi * t / d) ** 1.8) * 0.55
    elif k in ("pop", "pop_click", "soft_click", "click", "tick"):
        d = 0.065
        t = np.linspace(0, d, int(SR * d), False)
        f0 = 1150 if k != "pop" else 880
        sig = (np.sin(2 * np.pi * f0 * t) * 0.45
               + bp(R.normal(0, 1, len(t)), 800, 3200) * 0.35) * np.exp(-t * 75)
    elif k in ("keyboard_tap",):
        d = 0.06
        t = np.linspace(0, d, int(SR * d), False)
        sig = (np.sin(2 * np.pi * 950 * t) * 0.4
               + bp(R.normal(0, 1, len(t)), 900, 3400) * 0.3) * np.exp(-t * 85)
    elif k == "crack":  # انقسام خلية / كسر
        d = 0.36
        t = np.linspace(0, d, int(SR * d), False)
        burst = bp(R.normal(0, 1, len(t)), 450, 4200) \
            * (np.exp(-t * 28) + 0.6 * np.exp(-np.abs(t - 0.09) * 55))
        low = np.sin(2 * np.pi * np.cumsum(np.linspace(110, 40, len(t))) / SR) \
            * np.exp(-t * 14) * 0.65
        sig = burst * 0.55 + low
    elif k == "sub_drop":  # هبوط تركيز / خاتمة فكرة
        d = 0.65
        t = np.linspace(0, d, int(SR * d), False)
        f = np.linspace(98, 36, len(t))
        sig = np.sin(2 * np.pi * np.cumsum(f) / SR) \
            * np.sin(np.pi * np.clip(t / 0.06, 0, 1) * 0.5) \
            * np.exp(-t * 4.2) * 0.85
    elif k == "heartbeat":  # القلب والدوران
        d = 0.58
        t = np.linspace(0, d, int(SR * d), False)
        b1 = np.sin(2 * np.pi * 58 * t) * np.exp(-((t - 0.09) / 0.045) ** 2)
        b2 = 0.72 * np.sin(2 * np.pi * 52 * t) * np.exp(-((t - 0.28) / 0.05) ** 2)
        sig = lp(b1 + b2, 220) * 0.9
    elif k == "warm_bloom":  # خلاصة الدرس
        d = 0.95
        t = np.linspace(0, d, int(SR * d), False)
        env = np.clip(t / 0.18, 0, 1) * np.exp(-np.maximum(0, t - 0.18) * 3.2)
        sig = lp((np.sin(2 * np.pi * 261.6 * t)
                  + 0.65 * np.sin(2 * np.pi * 329.6 * t)
                  + 0.5 * np.sin(2 * np.pi * 392.0 * t)) * env * 0.26, 1800)
    elif k in ("marimba_step",):  # محطات المعطيات (سلم صاعد عبر pitch_step)
        d = 0.28
        t = np.linspace(0, d, int(SR * d), False)
        f0 = 392.0
        sig = lp((np.sin(2 * np.pi * f0 * t) * np.exp(-t * 14)
                  + 0.22 * np.sin(2 * np.pi * f0 * 2 * t)
                  * np.exp(-t * 32)) * 0.55, 2400)
    elif k == "shimmer":  # كشف معلومة مهمة
        d = 0.85
        t = np.linspace(0, d, int(SR * d), False)
        env = np.clip(t / 0.14, 0, 1) * np.exp(-np.maximum(0, t - 0.14) * 3.6)
        sig = lp((np.sin(2 * np.pi * 523.25 * t)
                  + 0.5 * np.sin(2 * np.pi * 659.25 * t)
                  + 0.3 * np.sin(2 * np.pi * 783.99 * t)) * env * 0.20, 2600)
    elif k == "chime_gentle":  # بطاقة فصل جديد
        d = 0.75
        t = np.linspace(0, d, int(SR * d), False)
        env = np.clip(t / 0.01, 0, 1) * np.exp(-t * 4.5)
        sig = lp((np.sin(2 * np.pi * 659.25 * t)
                  + 0.4 * np.sin(2 * np.pi * 987.77 * t)) * env * 0.3, 3000)
    elif k == "paper_flip":  # تقليب صفحة الكتاب
        d = 0.18
        t = np.linspace(0, d, int(SR * d), False)
        sig = bp(R.normal(0, 1, len(t)), 700, 3800) \
            * (np.sin(np.pi * t / d) ** 1.4) * 0.42
    elif k == "tension_swell":  # تشويق قبل النتيجة
        d = 0.90
        t = np.linspace(0, d, int(SR * d), False)
        env = (t / d) ** 1.6 * np.exp(-np.maximum(0, t - 0.72) * 14)
        sig = lp((np.sin(2 * np.pi * 110 * t)
                  + 0.5 * np.sin(2 * np.pi * 116.5 * t)
                  + 0.25 * R.normal(0, 0.3, len(t))) * env * 0.45, 900)
    else:  # افتراضي: نقرة ناعمة
        d = 0.14
        t = np.linspace(0, d, int(SR * d), False)
        sig = lp(np.sin(2 * np.pi * 360 * t) * np.exp(-t * 24) * 0.42, 1600)
    return np.column_stack([sig, sig]).astype("float32")


def pitch_shift(clip, ratio):
    """إزاحة طبقة تقريبية بإعادة العينات — تكفي لتنويع خفي/سلم صاعد."""
    import numpy as np
    if abs(ratio - 1.0) < 1e-3 or len(clip) < 32:
        return clip
    new_n = max(16, int(round(len(clip) / ratio)))
    x_old = np.linspace(0, 1, len(clip), endpoint=False)
    x_new = np.linspace(0, 1, new_n, endpoint=False)
    return np.column_stack([
        np.interp(x_new, x_old, clip[:, 0]),
        np.interp(x_new, x_old, clip[:, 1])]).astype("float32")


def find_audio(dirs, key):
    """يبحث عن ملف مؤثر حقيقي باسم مباشر أو جزئي."""
    import re as _re
    slug = _re.sub(r"[^a-z0-9_]+", "_", key.lower()).strip("_")
    for d in dirs:
        if not d or not os.path.isdir(d):
            continue
        for exact in (f"{slug}.wav", f"{slug}.mp3", f"{slug}.ogg", f"{slug}.m4a"):
            fp = os.path.join(d, exact)
            if os.path.exists(fp):
                return fp
        for f in sorted(os.listdir(d)):
            if f.lower().endswith((".wav", ".mp3", ".ogg", ".m4a")) \
                    and slug in f.lower():
                return os.path.join(d, f)
    return None


def build_bed(lesson_dir, events_path, total_dur, sfx_dirs, cache_dir, dry):
    """يبني سرير المؤثرات كاملاً — يعيد مصفوفة (N,2) أو None."""
    import numpy as np
    events = sorted(load_json(events_path),
                    key=lambda e: float(e.get("t", 0))) \
        if os.path.exists(events_path) else []
    if not events:
        return None, 0, []
    if dry:
        for ev in events:
            log(f"  (dry) {ev.get('t')}s → {ev.get('type')} "
                f"vol={ev.get('vol', 0.22)}")
        return None, len(events), []

    N = int(np.ceil(total_dur * SR))
    bed = np.zeros((N, 2), np.float32)
    cache, last_t, report = {}, {}, []

    for i, ev in enumerate(events):
        kind = str(ev.get("type", "soft_click")).strip().lower()
        t_ev = float(ev.get("t", 0))
        vol = float(ev.get("vol", 0.22))
        if t_ev < 0 or t_ev >= total_dur:
            continue
        # لباقة: لا تكرار فوري، وخفوت التكرار القريب
        if kind in last_t and (t_ev - last_t[kind]) < 0.35 \
                and "pitch_step" not in ev:
            continue
        if kind in last_t and (t_ev - last_t[kind]) < 3.0 \
                and "pitch_step" not in ev:
            vol *= 0.65
        last_t[kind] = t_ev

        if kind not in cache:
            fp = None
            if kind not in PROCEDURAL_ONLY:
                fp = find_audio(sfx_dirs + [cache_dir], kind)
            raw = load_48k(fp) if fp else synth(kind, seed=42 + i)
            peak = float(np.max(np.abs(raw))) or 1.0
            cache[kind] = (raw / peak * 0.85).astype("float32")

        clip = cache[kind]
        if "pitch_step" in ev:
            clip = pitch_shift(clip, 2.0 ** (float(ev["pitch_step"]) / 12.0))
        else:
            clip = pitch_shift(clip, 1.0 + (((i * 37) % 15) - 7) * 0.005)

        idx = int(t_ev * SR)
        end = min(N, idx + len(clip))
        bed[idx:end] += clip[:end - idx] * vol
        report.append(f"{t_ev:.1f}s {kind}")

    # سقف الذروة + خفوت نهائي
    peak = float(np.max(np.abs(bed))) or 1.0
    if peak > 0.30:
        bed *= 0.30 / peak
    fade = min(int(1.0 * SR), N)
    if fade > 0:
        bed[-fade:] *= np.linspace(1, 0, fade, dtype="float32")[:, None]
    return bed, len(events), report


def main():
    ap = argparse.ArgumentParser(description="محرك المؤثرات الصوتية EDUAI v2.2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--events", default=None,
                    help="مسار sfx_events.json (الافتراضي <الدرس>/sfx_events.json)")
    ap.add_argument("--dry-run", action="store_true",
                    help="اعرض الأحداث دون توليد")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) \
        else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log("خطأ: storyboard.json غير موجود")
        sys.exit(1)
    storyboard = load_json(sb_path)
    total = storyboard.get("totalDuration", 0)
    if total <= 0:
        log("خطأ: totalDuration غير صحيح في الستوري بورد")
        sys.exit(1)

    events_path = args.events or os.path.join(lesson_dir, "sfx_events.json")
    if not os.path.exists(events_path):
        log(f"لا يوجد {os.path.relpath(events_path, ROOT)} — لا مؤثرات لهذا الدرس")
        log("أنشئه بصيغة [{\"t\": 2.1, \"type\": \"pop\", \"vol\": 0.22}, ...] ثم أعد التشغيل")
        sys.exit(0)

    try:
        import numpy  # noqa: F401
        import scipy  # noqa: F401
    except ImportError:
        log("تنبيه: numpy/scipy غير مثبتتين — تخطّي المؤثرات الإجرائية")
        log("التثبيت الاختياري: python -m pip install numpy scipy")
        sys.exit(0)

    sfx_dirs = [os.path.join(ROOT, "assets", "sfx"),
                os.path.join(lesson_dir, "sfx")]
    cache_dir = os.path.join(lesson_dir, "sfx", "cache")
    bed, n_events, report = build_bed(lesson_dir, events_path, total,
                                      sfx_dirs, cache_dir, args.dry_run)
    if bed is None:
        log(f"{n_events} حدثاً (dry-run) — لا ملف ناتج")
        return

    from scipy.io import wavfile
    out_path = os.path.join(lesson_dir, "master", "sfx-bed.wav")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    wavfile.write(out_path, SR, (bed * 32767).astype("int16"))
    log(f"سرير المؤثرات: {os.path.relpath(out_path, ROOT)} "
        f"({n_events} حدثاً، {total:.1f} ث)")
    for r in report[:8]:
        log(f"  {r}")
    if len(report) > 8:
        log(f"  ... و{len(report) - 8} أخرى")
    log("يمزجه master.py تلقائياً عند وجود الملف (قبل الموسيقى والتطبيع)")


if __name__ == "__main__":
    main()
