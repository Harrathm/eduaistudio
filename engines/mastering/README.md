# Audio & Video Mastering — الإتقان الصوتي والمرئي (v2 / Unit 5)

> **الوحدة 5 من الإصدار الثاني**: صوت التعليق + الموسيقى + المؤثرات + الترجمة
> المتزامنة + تصدير نسخ متعددة — كل شيء وفق ملفات `profiles.json` بلا أرقام
> صلبة في الكود.

## الملفات

| الملف | الدور |
|---|---|
| `profiles.json` | ملفات الإتقان: standard / clean / burned-ar + كتالوج SFX + سياسة الموسيقى |
| `subtitles.py` | ترجمة متزامنة → SRT + ASS — **v2.2**: تجزئة واعية بالعرض (maxchars، لا نهاية على كلمة ربط، دمج الأيتام) |
| `master.py` | البناء الكامل: مسار صوتي زمني دقيق + موسيقى بـ ducking + loudnorm + نسخ — **v2.2**: يدمج سرير sfx-bed.wav ويوسم كل نسخة yuv420p/bt709 |
| `sfx.py` | **v2.2**: محرك مؤثرات — 16 مؤثراً إجرائياً (numpy/scipy) من `sfx_events.json` → `master/sfx-bed.wav` |
| `fetch_sfx.py` | **v2.2**: جلب مؤثرات CC0/ملكية عامة من Openverse/Wikimedia + سجل تراخيص |
| `qa_check.py` | **v2.2**: بوابة جودة ما قبل النشر (مدة/ألوان/صوت/ترجمة/توقيتات/ختام) + `--sheet` |

## خط الأنابيب الداخلي

```
voice/Sxx.mp3 (Unit 3) ──adelay@scene.start──┐
voiceover.wav (بشري كامل، إن وجد) ────────────┤
                                              ├─ voice-timeline.wav
sfx-bed.wav (v2.2، إن وُلّد بـ sfx.py) ────────┤
music bed (حلقة) ──sidechain ducking──────────┤
                                              ├─ audio-master.wav  (-16 LUFS, قمة -1 dB)
render/merged.mp4 (Unit 6 v1) ────────────────┤
master/<slug>_ar.srt/.ass ────────────────────┴─ نسخ النشر:
                                                   <slug>_standard_1080p.mp4
                                                   <slug>_standard_preview-720p.mp4
```

## التشغيل

```bash
# النسخة القياسية (صوت + موسيقى + SRT خارجي + 1080p و720p)
python engines/mastering/master.py output/<slug> --profile standard

# نسخة نقية للمراجعة الصفية (صوت فقط)
python engines/mastering/master.py output/<slug> --profile clean

# نسخة فيسبوك بترجمة محروقة
python engines/mastering/master.py output/<slug> --profile burned-ar

# معاينة سريعة أو فحص الأوامر قبل التنفيذ
python engines/mastering/master.py output/<slug> --preview
python engines/mastering/master.py output/<slug> --dry-run
```

## متطلبات

- `ffmpeg` مع `libx264` و`aac` (إلزامي — موجود في متطلبات v1).
- الموسيقى: ثلاثة ملفات مرفقة مولَّدة داخل الاستوديو (بلا أي حقوق)
  يستهلكها `standard` تلقائياً: السرير `assets/music/bed-ambient-loop.mp3`
  + موسيقى مقدمة العلامة `brand-intro-sting.mp3` (تُقصّ آلياً على لوحة
  الجينيريك) + موسيقى الخاتمة `brand-outro-sting.mp3` (نهايتها محاذية
  لنهاية الفيديو بتلاشٍ نظيف — v3.3). لاستبدالها أو فهم مقابض
  `gainDb`/`duckingDb` ومصادر CC0 الموثوقة واقتراحات مقاطع جاهزة:
  `assets/music/README.md`.
  ووثّق ترخيص أي ملف تنزّله في `output/<slug>/master/music-license.md`
  (القالب: `assets/music/music-license.template.md`). إن غاب أي ملف
  يُخطَّى بلا فشل — والنسخة بلا موسيقى إطلاقاً تبقى صوتاً فقط.
- المؤثرات (اختياري): ملفات `assets/sfx/whoosh-soft.mp3` ... وفق `sfxCatalog`.

## معايير الجودة المضمونة

| المعيار | القيمة | الأداة |
|---|---|---|
| الجهارة | -16 LUFS (معيار YouTube) | `loudnorm` |
| القمة | ≤ -1.0 dB | `loudnorm TP` |
| العينة | 48 kHz أحادي للصوت | `aresample` |
| بداية كل مشهد | مطابقة storyboard.start ± 20 ms | `adelay` بالمللي |
| الترجمة | 4–7 كلمات/سطر (سقف 12) | `subtitles.py` |
| faststart | نعم (بث أسرع على YouTube) | `+faststart` |

## قواعد صارمة

1. لا يشتغل قبل `/render` (يحتاج `render/merged.mp4` أو الفيديو النهائي v1).
2. لا يعدّل كود المشاهد ولا ملفات الصوت المصدر — كل نواتجه في `master/`.
3. أي فشل ffmpeg يُسجل حرفياً ويُكمل الباقي، ثم يخرج برمز 1 مع تقرير.
4. الموسيقى بلا ترخيص موثق = ممنوعة (سياسة القناة وYouTube Content ID).
