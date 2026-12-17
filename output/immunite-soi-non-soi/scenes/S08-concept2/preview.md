# S08 — عامل الريسوس (preview)

- **المشهد**: S08 · `remotion` · concept · الفصل C03 · **26 ث (780 إطاراً @30fps)**
- **compositionId**: `immunite-S08-concept`
- **الكود**: `engines/remotion2d/src/scenes/immunite-soi-non-soi/S08_concept.tsx`
- **البيانات**: `scene.json` (مجلد `S08-concept2`) · التركيب مسجّل في `engines/remotion2d/src/scenes/index.ts` (`register`، لا تعديل)
- **المعاينة**: `output/immunite-soi-non-soi/scenes/S08-concept2/preview.mp4` ✅ (رندر فعلي نجح)
- **الانتقالات**: `transitions.in/out = slide / fade` (TransitionStack RTL + EdgeFades)

## أمر المعاينة (المنفذ)

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S08-concept \
  ../../output/immunite-soi-non-soi/scenes/S08-concept2/preview.mp4 --frames=0-45 --scale=0.5
```

## أمر التصدير النهائي

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S08-concept \
  ../../output/immunite-soi-non-soi/render/scenes/S08.mp4 --codec=h264 --crf=18
```

## ماذا يعرض المشهد (حرفياً من storyboard)

تنفيذ `visualDescription` + `animationNotes`:

- **ChapterCard فتح الفصل C03** (150 إطاراً): «عامل الريسوس والمناعة المكتسبة» + عنوان فرعي + أيقونة `cell` + نطاق biology، يخرج بتلاشٍ.
- **AnimatedTitle**: «**عامل الريسوس (facteur Rhésus)**» + عنوان فرعي؛ onScreenText **«Rh+ 85% · Rh- بلا anti-D فطرية»**؛ مصطلحات `anticorps`, `système ABO`.
- **بطاقتان + كريتان حمراء مرسومتان SVG**:
  - **Rh+ (Rhésus positif)** مقابل **Rh- (Rhésus négatif)**؛ كرية Rh+ تحمل **علامة ملونة غشائية** (5 نقاط)، وكرية Rh- بدونها.
  - **تبديل بطاقتين Rh+/Rh-**: تمييز متناوب هادئ (glow + scale) بين البطاقتين/الكريتين.
- **CounterStat**: **85 → 85%** عدّاد متصاعد `countFrames=DUR.reveal=40` · label «من الأفراد Rh+» · نطاق biology — **F04**.
- **SmartArrow التعرض→التكوين** (يساراً): «تعرض Rh- لدم Rh+» → «تكوين anti-D لدى Rh-».
- **CalloutBadge warning→success عن anti-D**:
  - warning (`alert-triangle`): «لدى المريض Rh- مضاد anti-D فطري»
  - success (`check-circle`): «لا anti-D فطرية؛ تظهر بعد التعرض لـ Rh+»
- **CalloutBadge info**: «التوافق يُراعى في نظام ABO + عامل الريسوس معاً».

## المكوّنات المستعملة (المكتبة فقط — لا مكوّن جديد)

`SceneShell` · `AnimatedTitle` · **`ChapterCard`** · **`CounterStat`** · `CalloutBadge` · `SmartArrow` · `TransitionStack` (slide in / fade out).
بطاقات Rh+/Rh- وكريات حمراء مرسومة داخل الملف (لا مكوّن مشترك جديد). الأيقونات: `cell`, `alert-triangle`, `check-circle`.
كل الألوان/المدد/الخطوط/التباعد من `theme.ts`. (الأيقونات موجودة فعلياً في `assets/icons`.)

## الدقة العلمية (للمراجع — scientist)

- **عامل الريسوس (facteur Rhésus / Rhésus)**: مستضد غشائي **مستقل عن نظام ABO**.
- **Rh+**: 85% من الأفراد؛ **Rh-**: البقية — **F04**. (الرقم الوحيد في المشهد، من `lesson.json → facts`.)
- **لا توجد أضداد anti-D فطرية لدى Rh-؛ تظهر فقط بعد تعرضه لعامل Rh+** (keyTerms F…Rhésus + voiceover S08).
- **لا يُنقل الدم Rh+ لمستقبل Rh-؛ وإلا تكونت لديه anti-D وحدث تلحم** (انتقال إلى S09).
- **التوافق يُراعى في نظام ABO + عامل الريسوس معاً**.
- **التصور الخاطئ المصحَّح** (warning→success): «anti-D فطرية لدى Rh-» → لا، تظهر بعد التعرض.
- المصطلح الفرنسي بين قوسين أول ورود؛ ≤12 كلمة/عنصر؛ RTL؛ `direction: rtl`؛ الأرقام لاتينية (`Rh+`,`Rh-`,`85%`,`anti-D`)؛ لون biology مهيمن (الكريات الحمراء بلون `state.danger` من الثيم للتمثيل العلمي، والعلامة Rh بلون النطاق).

## تقني (scientific/technical)

- `transitions.in=slide, out=fade` → `TransitionStack kind="slide"` (RTL) + `kind="fade"`.
- ChapterCard 150 إطاراً + محتوى بعد `CHAPTER_FRAMES`؛ `durationInFrames=780` من `scene.json`.
- **إصلاح معروف مطلوب**: أضيف `import { domainColor } from "../../theme";` (السقالة كانت تستعمله دون استيراد). `S01` كمثال ناجح.
- التبديل يستخدم `useCurrentFrame` + `DUR.long`؛ لا ألوان صلبة.
- **تحقّق**: `npx tsc --noEmit` لا يُظهر أخطاء جديدة في المشهد. `python scripts/validate.py scene.json` = PASS.
  الرندر الفعلي نجح للإطارات 0-45 + المشهد كاملاً (780/780). (تنبيه تشغيلي غير متعلق: `package.json` فيه مفتاح `@types/react` مكرر.)
- **ملاحظة مراجعة بصرية**: لم أتمكن من تفقّد الصور بصرياً (لا دعم إدخال صور)؛ التحقّق بالرندر الناجح + البنية. يُنصح بعاينة `preview.mp4` بشرياً للتأكد من **الملاءمة الرأسية** (كثافة العناصر) وتوازن RTL. ملاحظة: `preview.mp4` بالأمر المنفذ `--frames=0-45` يعرض **ChapterCard C03** في أول ثانيتين ثم بداية المحتوى؛ لعاينة المحتوى كاملاً صدّر المشهد بالأمر النهائي.
