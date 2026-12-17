# S03 — الذات واللاذات (concept · C01)

**الملف:** `engines/remotion2d/src/scenes/immunite-soi-non-soi/S03_concept.tsx`
**المشهد المسجّل (compositionId):** `immunite-S03-concept`
**المدة:** 975 إطاراً = 32.5 ث @ 30fps · **الانتقالات:** in=slide / out=fade
**الفصل:** C01 «الذات واللاذات»
**مسار المعاينة:** `output/immunite-soi-non-soi/scenes/S03-concept/preview.mp4`

## أمر المعاينة (كما في scene.json)
```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S03-concept ../../output/immunite-soi-non-soi/scenes/S03-concept/preview.mp4 --frames=0-45 --scale=0.5
```
> ملاحظة: أول 150 إطاراً تعرض `ChapterCard` فتح الفصل؛ المحتوى يظهر بعدها. لرؤية المحتوى استخدم `--frames=0-45` للترجمة ثم معاينة لاحقة على إطارات >150.

## ماذا يعرض المشهد
- `ChapterCard number="01"` «الذات واللاذات» + شارة فصل `SceneShell chapter="الذات واللاذات"` أعلى اليمين، أيقونة `cell`.
- انتقال `TransitionStack kind="slide"` دخول + fade خروج.
- عنوان «الذات واللاذات» + المصطلحان (soi / non soi).
- **منصة أمنية عند بوابة خلية** (الرؤية المجازية): غشاء دائري + علامات جزيئية نابضة على السطح + أيقونة `cell`.
- **بطاقة هوية جزيئية** (HLA-style) تنزلق وتُمسح عليها شعاع فحص («بطاقة هوية جزيئية»).
- `SmartArrow direction="left"` «فحص العلامات».
- بطاقتا المسارين:
  - الذات (soi) · tone=success · شارة «تُمرَّر: بلا استجابة» + `check-circle`
  - اللاذات (non soi) · tone=danger · شارة «تُعزل: إنذار واستجابة مناعية» + `alert-triangle`
- `CalloutBadge` «التسامح (tolérance): عدم الاستجابة لمكوّنات الذات» + «المناعة الفطرية: حواجز + التهاب + بلعمة».

## ما يجب أن يلاحظه المراجع
- التمييز بين الذات/اللاذات باللون (success/danger) والنص.
- مصطلحات `soi` / `non soi` / `tolérance` / `marqueur moléculaire du soi` / `immunité naturelle` كما في storyboard.
- أن سهم التسلسل يشير يساراً (RTL)، والمحاذاة يميناً، والمدة 975 إطاراً، in=slide/out=fade.
