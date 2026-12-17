# S02 — بطاقة الأهداف (objectives)

**الملف:** `engines/remotion2d/src/scenes/immunite-soi-non-soi/S02_objectives.tsx`
**المشهد المسجّل (compositionId):** `immunite-S02-objectives`
**المدة:** 450 إطاراً = 15 ث @ 30fps · **الانتقالات:** in=fade / out=fade
**مسار المعاينة:** `output/immunite-soi-non-soi/scenes/S02-objectives/preview.mp4`

## أمر المعاينة (كما في scene.json)
```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S02-objectives ../../output/immunite-soi-non-soi/scenes/S02-objectives/preview.mp4 --frames=0-45 --scale=0.5
```

## ماذا يعرض المشهد
- بطاقة أهداف الدرس بأيقونة `target` تظهر أولاً.
- عنوان «أهداف الدرس» + عنوان فرعي + خط سفلي متدرج (`AnimatedTitle`).
- أربع شارات `CalloutBadge` تظهر تباعاً بتتابع stagger، مع ترقيم (01..04):
  1. الذات واللاذات (soi / non soi)
  2. المستضد والجسم المضاد (antigène / anticorps)
  3. فصائل الدم وقاعدة النقل (système ABO)
  4. التوافق النسيجي والذات المعدلة (HLA / soi modifié)
- التوقيتات المُتابعة مع جمل التعليق الصوتي (30 / 120 / 205 / 330 إطاراً).
- تلاشي fade دخول/خروج.

## ما يجب أن يلاحظه المراجع
- أن الشارات الأربع مطابقة لنص storyboard وأن المصطلحات الفرنسية بين قوسين.
- أن كل عنصر ≤12 كلمة، RTL، محاذاة يميناً.
- أن المدة 450 إطاراً، والانتقالات fade/fade.
