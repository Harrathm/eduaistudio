# S09 — عدم التوافق Rh والمناعة المكتسبة (preview)

- **المشهد**: S09 · `remotion` · process · الفصل C03 · **30.5 ث (915 إطاراً @30fps)**
- **compositionId**: `immunite-S09-process`
- **الكود**: `engines/remotion2d/src/scenes/immunite-soi-non-soi/S09_process.tsx`
- **البيانات**: `scene.json` (مجلد `S09-process2`) · التركيب مسجّل في `engines/remotion2d/src/scenes/index.ts` (`register`، لا تعديل)
- **المعاينة**: `output/immunite-soi-non-soi/scenes/S09-process2/preview.mp4` ✅ (رندر فعلي نجح)
- **الانتقالات**: `transitions.in/out = fade / fade` (TransitionStack + EdgeFades)

## أمر المعاينة (المنفذ)

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S09-process \
  ../../output/immunite-soi-non-soi/scenes/S09-process2/preview.mp4 --frames=0-45 --scale=0.5
```

## أمر التصدير النهائي

```bash
cd engines/remotion2d && npx remotion render src/index.tsx immunite-S09-process \
  ../../output/immunite-soi-non-soi/render/scenes/S09.mp4 --codec=h264 --crf=18
```

## ماذا يعرض المشهد (حرفياً من storyboard)

تنفيذ `visualDescription` + `animationNotes`. **المرحلة 1 — خط زمني أفقي من اليمين لليسار (RTL)**، خطوات staggered + **SmartArrow يساراً** + أيقونات `embryo`/`cell`/`check-circle`/`alert-triangle` + أرقام ترتيب:

1. **أم Rh- + جنين Rh+** · والأب Rh+ · ملاحظة «الولادة الأولى آمنة عادة» (embryo)
2. **خلط دموي عند الولادة** · خلط دم الجنين بدم الأم (cell)
3. **تكوّن anti-D لدى الأم** · مناعة مكتسبة بعد التعرض (check-circle)
4. **حمل ثانٍ بجنين Rh+** · الجنين يرث Rh+ من الأب (embryo)
5. **تلحم كريات الجنين** · **أنيميا انحلالية** · `agglutination` · **maladie hémolytique du nouveau-né** (alert-triangle)

**AnimatedTitle**: «عدم التوافق Rh والمناعة المكتسبة» + onScreenText **«أم Rh- + جنين Rh+ + anti-D»**؛ مصطلحات `facteur Rhésus`, `anticorps`, `agglutination`.

**المرحلة 2 — الوقاية**: **AnimatedTitle «الوقاية: حقن anti-D»** + أيقونة `syringe` + **CounterStat**: **72 ساعة** عدّاد `countFrames=DUR.reveal=40` · label «حقن anti-D للأم Rh- بعد الولادة» — **F05** + **CalloutBadge warning→success للوقاية** + **شارة تصحيح تصور شائع**.

## المكوّنات المستعملة (المكتبة فقط — لا مكوّن جديد)

`SceneShell` · `AnimatedTitle` · `SmartArrow` (يساراً) · `CounterStat` · `CalloutBadge` (warning→success/info) · `Icon` (`embryo`, `syringe`, `cell`, `check-circle`, `alert-triangle`) · `TransitionStack` (fade in/out).
الخط الزمني بـ flex RTL داخل الملف (لا مكوّن مشترك جديد). كل الألوان/المدد/الخطوط/التباعد من `theme.ts`. `import { domainColor } from "../../theme";`.

## الدقة العلمية (للمراجع — scientist)

التسلسل الموثَّق (لا حقائق مخترعة) — **F05 + F12 + misconception #5**:

- **الحالة الخطرة**: **أم Rh- وجنين Rh+ إذا كان الأب Rh+** (F12).
- **في الولادة الأولى يخلط دم الجنين فتتكون لدى الأم anti-D**؛ **الولادة الأولى آمنة عادة** (F12 + voiceover + misconception #5).
- **في الحمل الثاني بجنين Rh+ تعبر anti-D إلى الجنين فتتلحم كرياته الحمراء** (F12 + agglutination).
- **مسببة نقص دم (anémie) وتحللاً** = **الأنيميا الانحلالية لدى حديثي الولادة** (**maladie hémolytique du nouveau-né**، F12)؛ وقد تكون مميتة.
- **الوقاية**: **حقن الأم Rh- بمضادات anti-D خلال 72 ساعة بعد الولادة** (F05). (الرقم الوحيد في المشهد، 72 = F05.value، وحدته h.)
- **التصور الخاطئ المصحَّح** (warning→success، misconception #5): «الأم Rh- آمنة دائماً» / «تلف الطفل في أول مرة» → الخطر بدءاً من **الحمل الثاني**؛ المنع بحقن anti-D خلال 72 ساعة.
- **المناعة المكتسبة**: تكوّن anti-D بعد التعرض (مناعة مكتسبة) ثم تؤثر في الحمل التالي.
- المصطلح الفرنسي بين قوسين أول ورود؛ ≤12 كلمة/عنصر؛ RTL؛ `direction: rtl`؛ الأرقام لاتينية؛ لون biology مهيمن.

## تقني (scientific/technical)

- `transitions.in=fade, out=fade` → `TransitionStack kind="fade"`.
- مرحلتان عبر `<Sequence>` (560 / 355 إطاراً) مع `durationInFrames` محسوبة؛ إجمالي 915.
- `CounterStat to={72} suffix="ساعة"`؛ سهم `SmartArrow direction="left"`.
- **تحقّق**: `npx tsc --noEmit` لا يُظهر أخطاء جديدة في المشهد. `python scripts/validate.py scene.json` = PASS.
  الرندر الفعلي نجح للإطارات 0-45 + المشهد كاملاً (915/915). (تنبيه تشغيلي غير متعلق: `package.json` فيه مفتاح `@types/react` مكرر.)
- **ملاحظة مراجعة بصرية**: لم أتمكن من تفقّد الصور بصرياً (لا دعم إدخال صور)؛ التحقّق بالرندر الناجح + البنية. يُنصح بعاينة `preview.mp4` بشرياً للتأكد من **الملاءمة الرأسية/الأفقية** للخط الزمني (5 خطوات) وتوازن RTL. ملاحظة: `preview.mp4` بالأمر `--frames=0-45` يعرض بداية المرحلة 1؛ لعاينة المرحلة 2 صدّر المشهد بالأمر النهائي.
