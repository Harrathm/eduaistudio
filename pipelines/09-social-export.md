# Pipeline 09 — التصدير الاجتماعي (Unit 6: Social Media Export)

> **المدخل**: `master/` أو `render/` (الفيديو النهائي) + `render/scenes/Sxx.mp4`
> **المخرجات**: `social/` — أربع صيغ + مصغرات + بيانات نشر + social-export.json
> **الوكيل**: social-exporter | **الأمر**: `/export-social`

## الخطوات

| # | الخطوة | الأداة | بوابة |
|---|---|---|---|
| 1 | تحديد المنصات مع المستخدم | youtube/facebook/reels/tiktok | قرار نشر |
| 2 | المقطع المختصر للعموديات | `export.py → select_highlight_scenes` | عرض المشاهد على المستخدم |
| 3 | إعادة التأطير 9:16 | blur-pad (افتراضي) أو center-crop | — |
| 4 | تصدير المنصات | مواصفات `config/social.formats.json` | — |
| 5 | المصغرات | `thumbnails.py` (سطر الجذب من intro) | **بشرية: رؤية PNG** |
| 6 | بيانات النشر (عنوان/وصف/وسوم/فصول) | قوالب `metadata.json` | **بشرية إلزامية** |
| 7 | التحقق | `validate.py social/social-export.json` | آلية |

## منطق المقطع المختصر

```
دائماً: intro (Hook) + outro (CTA)
بالأولوية حسب المنصة:
  reels  → concept → process → 3d → summary     (الهدف 60 ث، السقف 90)
  tiktok → quiz → concept → process → summary   (الهدف 75 ث، السقف 180)
التجميع: concat من render/scenes/ — بلا إعادة ترميز
```

## خريطة الأوامر

```bash
python engines/social-export/export.py output/<slug> --platform all
python engines/social-export/thumbnails.py output/<slug>
python scripts/validate.py output/<slug>/social/social-export.json
```

## سياسة النشر (لا استثناء)

1. **لا رفع آلي** — الأداة تولّد الملفات والبيانات، والرفع يدوي من المستخدم.
2. بيانات النشر تُراجَع نصاً كاملاً قبل الرفع.
3. أوقات الذروة التونسية للنشر: 13:00–14:00 و20:00–22:30.
4. فيسبوك: رابط يوتيوب في تعليق مثبت لا في المنشور.
