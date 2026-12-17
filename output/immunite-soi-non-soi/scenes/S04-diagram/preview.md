# S04 — المستضد والجسم المضاد (diagram · C01)

**الملف:** `engines/remotion2d/src/scenes/immunite-soi-non-soi/S04_diagram.tsx`
**المشهد المسجّل (compositionId):** `immunite-S04-diagram`
**المدة:** 780 إطاراً = 26 ث @ 30fps · **الانتقالات:** in=fade / out=fade
**الفصل:** C01 «الذات واللاذات»
**مسار المعاينة:** `output/immunite-soi-non-soi/scenes/S04-diagram/preview.mp4`

## أمر المعاينة (كما في scene.json)
```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S04-diagram ../../output/immunite-soi-non-soi/scenes/S04-diagram/preview.mp4 --frames=0-45 --scale=0.5
```

## ماذا يعرض المشهد
- عنوان «المستضد والجسم المضاد» + المصطلح الفرعي.
- **جزيء مستضد كبير** مرسوم بـ SVG يُكشف بقناع (`clipPath` reveal)، مع **ثلاث محددات مستضدية (épitopes)** بارزة نابضة، واحدة منها بلون العلامة المطابق للارتباط.
- **جسم مضاد Y** (`anticorps`) ينزلق ويرتبط بدقة بالمحدد المطابق، مع توهج ارتباط.
- ثلاث تسميات موصولة `DiagramLabel` تباعاً:
  - المستضد · `antigène`
  - محدد مستضدي · `déterminant antigénique`
  - جسم مضاد · `anticorps`
- تعريف كاريوكي `KineticText`: «المستضد جزيء يتعرّف عليه الجهاز المناعي فيطلق استجابة نوعية» (توقيتات تقديرية 130 كلمة/دقيقة؛ البديل المؤقت حتى توليد `voice/voice.json`).
- مثال مصغّر + `Icon name="atom"`: **anti-A مع agglutinogène A** (`agglutinogène A + agglutinine anti-A`).
- تلاشي fade دخول/خروج، أيقونة `atom`.

## ما يجب أن يلاحظه المراجع
- أن المحددات المستضدية والجسم المضاد والعلامة المطابقة بنفس اللون، وربط Y بالمحدد.
- مصطلحات `antigène` / `déterminant antigénique` (= `épitope`) / `anticorps` بين قوسين وكـ`term`.
- **ملاحظة للمدير:** storyboard يذكر «مثالان صغيران»؛ السقالة تعرض مثالاً واحداً (`anti-A` مع `agglutinogène A`). المثال المقصود ثانياً غير مسمّى صراحةً في storyboard — يُرجى التأكيد.
- ملاحظة تقنية: `KineticText` بتوقيتات تقديرية حتى تتوفر Unit 3 (`voice/voice.json`).
- المدة 780 إطاراً، in=fade/out=fade، RTL.
