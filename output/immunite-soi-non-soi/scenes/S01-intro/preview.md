# S01 — افتتاحية مدهشة (intro)

**الملف:** `engines/remotion2d/src/scenes/immunite-soi-non-soi/S01_intro.tsx`
**المشهد المسجّل (compositionId):** `immunite-S01-intro`
**المدة:** 255 إطاراً = 8.5 ث @ 30fps · **الانتقالات:** in=fade / out=fade
**مسار المعاينة:** `output/immunite-soi-non-soi/scenes/S01-intro/preview.mp4`

## أمر المعاينة (كما في scene.json)
```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S01-intro ../../output/immunite-soi-non-soi/scenes/S01-intro/preview.mp4 --frames=0-45 --scale=0.5
```

## ماذا يعرض المشهد
- خلفية مختبر كحلية هادئة (`SceneShell quiet`).
- عنوان الدرس «المناعة: الذات واللاذات» يهبط بارتداد `spring` (`AnimatedTitle`) + خط سفلي متدرج.
- العنوان الفرعي: «عامل الريسوس (facteur Rhésus) علامة جزيئية للذات».
- عدّاد عملاق (`CounterStat`) يتصاعد إلى **85** مع `suffix=%` و`label=من الأفراد Rh+`، يبدأ بعد 40 إطاراً، `countFrames=DUR.reveal`.
- أيقونة خلية نابضة `Icon name="cell"` بجانب العدّاد مع هالة توهج ناعم وحلقة غشاء.
- تلاشي نظيف `TransitionStack kind="fade"` دخول/خروج.

## ما يجب أن يلاحظه المراجع
- أن الرقم **85%** و«من الأفراد Rh+» ظاهران ومقروءان، والمصطلح الفرنسي `facteur Rhésus` بين قوسين (قاعدة أول ورود).
- أن العنوان يظهر بترتيب RTL، والمحاذاة يميناً.
- أن النصوص ≤12 كلمة لكل عنصر.
- أن المدة 255 إطاراً بالضبط، والانتقالات fade/fade كما في storyboard.
- الحقيقة المستعملة: F04 (85% من الأفراد Rh+).
