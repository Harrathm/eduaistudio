# Pipeline 07 — التعليق الصوتي (Unit 3: AI Voice Engine)

> **المدخل**: ستوري بورد معتمد + voiceover.md
> **المخرجات**: `voice/Sxx.mp3` لكل مشهد + `voice/voice.json` (نص + صوت + توقيتات كلمات)
> **الوكيل**: voice-engineer | **الأمر**: `/voice`

## الخطوات

| # | الخطوة | الأداة | بوابة |
|---|---|---|---|
| 1 | تأكيد اعتماد الستوري بورد | فحص `reviewStatus` لكل مشهد | بشرية (سابقة) |
| 2 | قرار اللغة والنبرة مع المستخدم | `engines/voice/voices.json` + لغة الدرس من الستوري بورد (v2.4) | قرار هوية القناة |
| 3 | كتابة نصوص المشاهد المجزأة | `tts_generate.py` (يكتب `voice/Sxx.txt`) | — |
| 4 | توليد الصوت (أو إعداد تسجيل بشري) | `tts_generate.py --provider edge-tts\|human` | — |
| 5 | المزامنة كلمة-بكلمة | `sync_asr.py` (استماع فعلي ASR — أو `sync.py` للتقدير) | — |
| 6 | التحقق | `validate.py voice/voice.json` | آلية |
| 7 | عينة استماع للموافقة | المستخدم يسمع S01 وS06 | **بشرية** |

## مصیر التوقيتات

```
voice/voice.json → words[].start/end
    ├── Remotion: KineticText(words=...) — كاريوكي التعاريف
    ├── Mastering: subtitles.py — أسطر الترجمة المتزامنة
    └── Review: فحص سرعة السرد الضمنية لكل مشهد
```

## بدائل المسار

- **مزامنة دقيقة (v2.2)**: `python engines/voice/sync_asr.py output/<slug>` — يستمع
  للملفات عبر Whisper ويحاذي النص؛ بلا نموذج مثبت يهبط تلقائياً إلى
  silencedetect (توزيع حسب فترات الكلام) — أدق من التقدير دائماً.
  التثبيت الاختياري: `pip install faster-whisper`.
  `sync.py` يحمي نتائجها ولا يدوس عليها (إلا بـ `--force`).
- **تسجيل بشري كامل**: `--provider human` ثم ضع `voiceover.wav` — ثم
  `sync_asr.py --update-storyboard` يوزّع الكلام على المشاهد ويحدّث
  أزمنة الستوري بورد لتطابق التسجيل الفعلي.
- **مشهد واحد**: `--only S06` يعيد المشهد دون مساس بالبقية (فلسفة الاستوديو).
- **لغة الدرس (v2.4)**: تُقرأ تلقائياً من `storyboard.voiceoverLanguage` —
  درس fr يولّد بصوت fr-FR ونصه من voiceover.fr دون أي وسيط إضافي.
- **نسخة لغة أخرى لدرس عربي**: `--lang fr-FR --only S05` لمقاطع المصطلحات فقط.
