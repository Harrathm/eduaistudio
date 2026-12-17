# S05 — فصائل الدم في نظام ABO (diagram · C02)

**الملف:** `engines/remotion2d/src/scenes/immunite-soi-non-soi/S05_diagram.tsx`
**المشهد المسجّل (compositionId):** `immunite-S05-diagram`
**المدة:** 810 إطاراً = 27 ث @ 30fps · **الانتقالات:** in=slide / out=fade
**الفصل:** C02 «العلامات الجزيئية للذات في الدم — نظام ABO»
**مسار المعاينة:** `output/immunite-soi-non-soi/scenes/S05-diagram2/preview.mp4`

## أمر المعاينة (كما في scene.json)
```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S05-diagram ../../output/immunite-soi-non-soi/scenes/S05-diagram2/preview.mp4 --frames=0-45 --scale=0.5
```
> ملاحظة: أول 150 إطاراً تعرض `ChapterCard` فتح الفصل C02؛ البطاقات الأربع تظهر بعدها بتتابع.

## ماذا يعرض المشهد
- `ChapterCard number="02"` «فصائل الدم في نظام ABO» + أيقونة `droplets` + شارة فصل + in=slide.
- عنوان «فصائل الدم في نظام ABO» + المصطلحات (système ABO / agglutinogène / agglutinine).
- شارة `CounterStat to={4}` «فصائل في نظام ABO».
- **أربع بطاقات** فصائل A وB وAB وO بتتابع، كل بطاقة:
  - كرية حمراء تحمل علامات غشائية ملونة **A/B** (أو بلا علامات في O)
  - العلامة: `agglutinogène A/B/…` أو «بلا مستضدات التلحم»
  - `SmartArrow direction="down"` من الكريات إلى البلازما
  - بلازما «في البلازما (plasma)» + أضداد التلحم أو «لا أضداد»
- **توازن الفصيلة** (ما على الكريات + ما في البلازما):
  - A: agglutinogène A · anti-B
  - B: agglutinogène B · anti-A
  - AB: A + B · لا أضداد
  - O: بلا مستضدات · anti-A + anti-B
- تسميتا مفتاح `DiagramLabel`: مستضد التلحم · `agglutinogène` / ضد التلحم · `agglutinine`.
- الحقائق: F01/F02/F03.

## ما يجب أن يلاحظه المراجع
- أن الفصائل A·B·AB·O صحيحة والتوازن معروض لكل فصيلة (F01/F02/F03).
- أن الأربع بطاقات بتتابع، سهم البلازما من الكريات، والمصطلحات الفرنسية صحيحة.
- أن المدة 810 إطاراً، in=slide/out=fade، RTL، والمحاذاة يميناً.
