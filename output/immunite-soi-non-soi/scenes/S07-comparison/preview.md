# S07 — قاعدة النقل الدموي (preview)

- **المشهد**: S07 · `remotion` · comparison · الفصل C02 · **30.5 ث (915 إطاراً @30fps)**
- **compositionId**: `immunite-S07-comparison`
- **الكود**: `engines/remotion2d/src/scenes/immunite-soi-non-soi/S07_comparison.tsx`
- **البيانات**: `scene.json` · التركيب مسجّل في `engines/remotion2d/src/scenes/index.ts` (`register`، لا تعديل)
- **المعاينة**: `output/immunite-soi-non-soi/scenes/S07-comparison/preview.mp4` ✅ (رندر فعلي نجح)
- **الانتقالات**: `transitions.in/out = fade / fade` (TransitionStack + EdgeFades)

## أمر المعاينة (المنفذ)

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S07-comparison \
  ../../output/immunite-soi-non-soi/scenes/S07-comparison/preview.mp4 --frames=0-45 --scale=0.5
```

## أمر التصدير النهائي

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S07-comparison \
  ../../output/immunite-soi-non-soi/render/scenes/S07.mp4 --codec=h264 --crf=18
```

## ماذا يعرض المشهد (حرفياً من storyboard)

تنفيذ `visualDescription` + `animationNotes` بثلاث مراحل:

1. **مرحلة 1 — ComparisonSplit (RTL)**: AnimatedTitle «**لا تلتقي مستضدات المتبرع بأضداد المستقبل**» +
   عنوان فرعي «النقل الدموي (transfusion sanguine): التوافق في نظام ABO + عامل الريسوس معاً» +
   مصطلحان `système ABO` / `facteur Rhésus`. شاشة مقسومة:
   - **«نقل آمن (compatible)» يميناً** (يُقرأ أولاً، أيقونة `check-circle`): لا تلتقي مستضدات المتبرع بأضداد المستقبل · التوافق في ABO وعامل الريسوس معاً · **مثال: مستقبل AB عام القبول في ABO**.
   - **«نقل ممنوع (incompatible)» يساراً** (أيقونة `alert-triangle`): مستضد المتبرع يلتقي ضده لدى المستقبل · **تلحم كريات دم المستقبل (agglutination)** · **مثال: مستقبل O لا يقبل دم A**.
   - شارة «مقابل» في المنتصف + **SmartArrow يساراً** «تدفق الدم من المتبرع إلى المستقبل».
2. **مرحلة 2 — جدول التوافق (متبرع↔مستقبل)**: شبكة 6 أعمدة، خلايا تظهر **تباعاً (stagger)**:
   الفصيلة · مستضدات الكريات · أضداد البلازما · يستقبل من · يتبرع إلى · **عمود عامل الريسوس**؛
   الفصائل الأربعة **A · B · AB · O**؛ هامش Rh كامل. **المستقبل O لا يقبل سوى دم O**؛ **المستقبل AB عام القبول، المتبرع AB لا يتبرع إلا لـ AB**.
3. **مرحلة 3 — تصور خاطئ → تصحيح (warning→success)** + مثال O مقابل A + تذكير:
   - warning (`alert-triangle`): «المجموعة O خالية من المستضدات، فلا تحتاج أضداداً»
   - success (`check-circle`): «لكن بلازمتها تحوي anti-A و anti-B؛ لا يقبل سوى دم O»
   - مثالان مصغّران: **مستقبل O + متبرع A → تلحم** · **مستقبل O + متبرع O → آمن**
   - info: «التوافق يُراعى في نظام ABO + عامل الريسوس معاً»

## المكوّنات المستعملة (المكتبة فقط — لا مكوّن جديد)

`SceneShell` · `AnimatedTitle` · **`ComparisonSplit`** · `CalloutBadge` (info/success/warning/danger) ·
`SmartArrow` (يساراً) · `Icon` (`check-circle`, `alert-triangle`, `cell`) · `TransitionStack` (fade in/out).
الجدول بـ CSS grid داخل ملف المشهد (لا مكوّن مشترك جديد). كل الألوان/المدد/الخطوط/التباعد من `theme.ts`
(`COLORS`, `DUR`, `STAGGER`, `SPACING`, `FONTS`, `TEXT_SIZES`, `RADIUS`, `GLASS`, `SHADOW`, `SPRING`, `domainColor`, `stateColor`).

## الدقة العلمية (للمراجع — scientist)

- **القاعدة الذهبية (F13)**: «لا تلتقي مستضدات المتبرع مع أضدادها لدى المستقبل.» ما لدى المتبرع من أجسام مضادة مخفف بالدم لدى المستقبل فلا يضر.
- **التوافق معاً**: ABO + عامل الريسوس (مناعة S08/lesson). النقل يشترط التوافق في الاثنين.
- **الفصائل الأربعة (F01)** + **agglutinogènes A/B (F02)** + **agglutinines anti-A/anti-B (F03)**. مثال **O لا يقبل A** (misconception #3)؛ **AB مستقبل عام في ABO** (misconception #4).
- **مشتقات جدول التوافق** («يستقبل من/يتبرع إلى») **ليست حقائق جديدة**: مشتقة مباشرة من F13+F02+F03؛ لا أرقام مخترعة.
- **عامل الريسوس**: مستقبل Rh+ يستقبل Rh+/Rh-؛ مستقبل Rh- يستقبل Rh- فقط (misconception #1 lesson.json). ظهور «Rh+ 85%» في هامش الجدول من **F04**.
- **التصور الخاطئ المصحَّح** (warning→success): «المجموعة O تعني عدم وجود أي مستضد أو جسم مضاد» → O خالية من agglutinogènes لكن بلازمتها تحوي anti-A+anti-B؛ لا يقبل سوى O (misconception #3 lesson.json + voiceover S07 + S13).
- **التلحم** يحدث عند لقاء مستضدات المتبرع بأضدادها لدى المستقبل، لا بسبب أجسام المتبرع (misconception #2 lesson.json).
- المصطلح الفرنسي بين قوسين أول ورود؛ ≤12 كلمة/عنصر؛ RTL؛ أرقام لاتينية؛ لون biology مهيمن.

## تقني (scientist/technical)

- `transitions.in=fade, out=fade` → `TransitionStack kind="fade"` في بداية/نهاية `DUR.long`.
- ثلاث مراحل عبر `<Sequence>` (480/300/135 إطاراً) مع `durationInFrames` محسوبة؛ إجمالي 915.
- **إصلاح معروف مطلوب**: أضيف `import { domainColor } from "../../theme";` (السقالة كانت تستعمله دون استيراد).
- **خلل مشترك مُبلَّغ**: `ComparisonSplit.tsx` يقرأ `COLORS.shadow.card` و`COLORS.shadow` غير موجود (typecheck + **كراش وقت التشغيل**). **لم يُعدَّل المكوّن المشترك.** أُضيف **shim وقت التشغيل داخل ملف المشهد فقط** يعيد `COLORS.shadow = SHADOW` (إضافة، لا حذف) فينجح الرندر. الإصلاح النظيف للمدير: `COLORS.shadow` أو `SHADOW.card` في `ComparisonSplit`.
- **تحقّق**: `npx tsc --noEmit` لا يُظهر أخطاء جديدة في المشهد (الخطأ الوحيد القديم `ComparisonSplit COLORS.shadow`). `python scripts/validate.py scene.json` = PASS.
  الرندر الفعلي نجح للإطارات 0-45 + المشهد كاملاً (915/915). (تنبيه تشغيلي غير متعلق: `package.json` فيه مفتاح `@types/react` مكرر.)
- **ملاحظة مراجعة بصرية**: لم أتمكن من تفقّد الصور بصرياً (لا دعم إدخال صور)؛ التحقّق بالرندر الناجح + البنية. يُنصح بعاينة `preview.mp4` بشرياً للحمل المعرفي والتوازن RTL.
