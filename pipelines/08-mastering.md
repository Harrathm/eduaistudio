# Pipeline 08 — الإتقان الصوتي والمرئي (Unit 5: A/V Mastering)

> **المدخل**: `render/merged.mp4` + `voice/voice.json` + `assets/music/` (اختياري)
> **المخرجات**: `master/` — الصوت المتقن + SRT/ASS + نسخ النشر + بيان الإتقان
> **الوكيل**: mastering-engineer | **الأمر**: `/master`

## الخطوات

| # | الخطوة | الأداة | بوابة |
|---|---|---|---|
| 1 | جرد المدخلات (فيديو مدموج + بيان صوت) | فحص وجود | آلية |
| 2 | توليد الترجمة المتزامنة | `subtitles.py` → SRT + ASS بلغة الدرس (v2.4: `<slug>_<ar|fr|en>`) | — |
| 3 | اختيار ملف الإتقان مع المستخدم | `profiles.json`: standard/clean/burned-ar | قرار نشر |
| 4 | سرير المؤثرات (اختياري) | `sfx_events.json` → `sfx.py` → `master/sfx-bed.wav` | — |
| 5 | تركيب المسار الصوتي الزمني | `master.py` — adelay لكل مشهد عند `scene.start` | — |
| 6 | الموسيقى + Ducking + التطبيع | sidechaincompress + loudnorm (-16 LUFS) | — |
| 7 | نسخ التصدير بوسوم BT.709 | 1080p + 720p (+ ترجمة محروقة للفيسبوك) | — |
| 8 | بوابة الجودة النهائية | `qa_check.py` (+ `--sheet` لوحة مصغرات) | **آلية صارمة** |

## الملفات الثلاثة

| الملف | متى | المسارات |
|---|---|---|
| `standard` | النشر على YouTube | صوت + موسيقى + SRT خارجي + 1080p/720p |
| `clean` | المراجعة الصفية والتسميع | صوت فقط |
| `burned-ar` | Facebook (مشاهدة صامتة) | ترجمة ASS محروقة — بلغة الدرس أياً كانت (v2.4) |

## خريطة الأوامر

```bash
# المؤثرات (اختياري — أنشئ sfx_events.json أولاً)
python engines/mastering/fetch_sfx.py output/<slug>   # ينزّل CC0 ويوثق التراخيص
python engines/mastering/sfx.py output/<slug>          # يولّد master/sfx-bed.wav

python engines/mastering/subtitles.py output/<slug>
python engines/mastering/master.py output/<slug> --profile standard
python engines/mastering/master.py output/<slug> --preview      # 720p سريعة

# بوابة الجودة قبل أي نشر (v2.2)
python engines/mastering/qa_check.py output/<slug> --sheet
python scripts/validate.py output/<slug>/master/<slug>_standard.json
```

## ملاحظات ملزمة

- الجهارة -16 LUFS وقمة -1 dB معيار YouTube — لا استثناء.
- الموسيقى بلا ترخيص موثق = نسخة بصوت فقط (لا فشل للخط).
- كل نسخة نهائية تخرج `yuv420p` موسومة `bt709` — يتحقق منها `qa_check.py`.
- مؤثر من `fetch_sfx.py` بلا سطر في `sfx/cache/licenses.json` = لا يُستعمل.
- الملفات الوسيطة (voice-timeline.wav) تبقى — إعادة الإتقان أسرع بها.
