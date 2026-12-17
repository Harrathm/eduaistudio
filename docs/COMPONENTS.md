# كتالوج مكوّنات Remotion — المكتبة القابلة لإعادة الاستخدام

الموقع: `engines/remotion2d/src/components/`. القاعدة: **أعد الاستخدام قبل الإنشاء** —
إن لم يوجد هنا ما يغطي حاجتك، ناقش المدير قبل كتابة مكوّن جديد.

كل الألوان والمدد والخطوط تُستورد من `src/theme.ts` (المصدر: `config/*.json`).

## المعاينة السريعة

```bash
cd engines/remotion2d && npm install
npm run verify        # بوابة الجودة: 8 قواعد + typecheck — يجب أن تمر بصفر أخطاء
npm run dev           # افتح Remotion Studio واختر EduaiStories (معرض كل المكوّنات) أو EduaiDemo
```

التسجيل: كل مشهد درسي يسجل نفسه في `src/scenes/index.ts` (راجع Pipeline 03).
بوابة الجودة التفصيلية وقواعد المساهمة: `engines/remotion2d/README.md`.

---

## 1) SceneShell — قلب كل مشهد

الحاوية الأساسية: خلفية أرجوانية + شبكة مختبرية + توهجان + شارة فصل + شريط تقدم.

```tsx
<SceneShell chapter="بنية الجهاز التناسلي" domain="anatomy" quiet>
  {محتوى المشهد}
</SceneShell>
```

| الخاصية | النوع | الدور |
|---|---|---|
| `chapter` | string? | نص شارة الفصل أعلى اليمين |
| `domain` | string? | نطاق تلوين الشارة والشريط (biology/hormone/...) |
| `quiet` | boolean | تخفيف الخلفية للمشاهد المخططاتية |
| `showProgress` | boolean | شريط التقدم السفلي (عطّله في الخاتمة) |

## 2) AnimatedTitle — عنوان متحرك

```tsx
<AnimatedTitle title="الخصية (Testicule)" subtitle="مصنع النطائف والهرمونات" domain="biology" delay={6} />
```

خصائص: `title` / `subtitle` / `align: right|center` / `domain` / `size` / `delay`.

## 3) ChapterCard — فاصل فصل

```tsx
<ChapterCard number="02" title="بنية الجهاز التناسلي" subtitle="التشريح والأنسجة" icon="testis" domain="anatomy" />
```

## 4) Icon — أيقونة المكتبة (50 أيقونة)

```tsx
<Icon name="dna" size={64} color={COLORS.domain.genetics} delay={12} />
```

التلوين تلقائي بأي لون (تقنية mask). الأسماء في `assets/icons/ICONS.md`.

## 5) SmartArrow — سهم يُرسم رسماً

```tsx
<SmartArrow direction="left" length={240} label="مسار النطائف" color={COLORS.domain.anatomy} delay={20} />
```

خصائص: `direction: left|right|up|down` (الافتراضي left = اتجاه التسلسل RTL) /
`dashed` للعلاقات الضعيفة / `label` تحت السهم.

## 6) DiagramLabel — تسمية موصولة بنقطة

```tsx
<DiagramLabel x={76} y={34} text="الأنابيب المنوية" term="Tubes séminifères" side="right" domain="anatomy" delay={30} />
```

`x,y` نسب مئوية من الحاوية. نبضة + خط يُرسم + بطاقة تنبض. العنصر الأساس
لكل المخططات التشريحية. `dir: "rtl" | "ltr"` (défaut "rtl") aligne le texte
de la carte à gauche pour les leçons fr/en (AGENTS.md §7).

## 7) CalloutBadge — رقاقة تنبيه

```tsx
<CalloutBadge text="حرارة أقل من الجسم بـ 2-3 درجات" icon="thermometer" tone="info" delay={40} size="s" />
```

`tone: info | success | warning | danger`.

## 8) CounterStat — عدّاد متصاعد

```tsx
<CounterStat to={100} suffix="مليون" label="نطفة يومياً تقريباً" domain="genetics" delay={20} />
```

خصائص: `from` / `decimals` / `prefix` / `countFrames`.

## 9) FormulaCard — بطاقة معادلة بكشف عمودي

```tsx
<FormulaCard formula={<>2n → n → n</>} caption="الانقسام الاختزالي (Méiose)" domain="genetics" />
```

للصيغ البسيطة نصياً — المعادلات الرياضية الحقيقية → Manim.

## 10) QuizCard — سؤال تقييمي مصغر

```tsx
<QuizCard question="أين تفرز خلايا لايديغ التستوستيرون؟"
  options={["داخل الأنابيب", "بين الأنابيب", "في البربخ", "على الغمد"]}
  correctIndex={1} revealAt={62} />
```

`revealAt` = إطار كشف الجواب (null = بلا كشف).

## 11) SummaryMap — خريطة ملخص

```tsx
<SummaryMap center="الوظيفة التناسلية عند الرجل" centerIcon="testis" domain="biology"
  branches={[
    { icon: "sperm", label: "تكوّن النطائف", term: "Spermatogenèse" },
    // حتى 6 فروع
  ]} />
```

## 12) LowerThird — شريط تعريف سفلي

```tsx
<LowerThird title="الخصية (Testicule)" subtitle="غدة مزدوجة الوظيفة" icon="testis" domain="anatomy" delay={50} />
```

## 13) EndCard — الخاتمة

```tsx
<EndCard lessonTitle="الوظيفة التناسلية عند الرجل" nextLesson="الوظيفة التناسلية عند المرأة" />
```

الشعار الرسمي من `assets/brand/logo-white.png` (PNG من القناة — v3.0.1، لا
يُعاد بناؤه برمجياً). الشعار الأبيض للخلفيات الكحلية، والنسخة الكحلية
`logo-full.png` للخلفيات الفاتحة.

---

## أصول أخرى جاهزة

| الأصل | الموقع | الاستعمال |
|---|---|---|
| الخلفيات (4) | `assets/backgrounds/` | مرجع لوني لـ Manim/Blender أو طبقة `<img>` خلفية |
| الشعارات | `assets/brand/` | PNG رسمية: logo-full كحلي + logo-white أبيض + logo-mark أيقونة + logo-watermark علامة مائية |
| الخطوط | `assets/fonts/` | نسخة احتياطية دون اتصال (راجع README داخلها) |

## قواعد مشهد درسي جديد (ملخص)

1. الكود: `src/scenes/<slug>/Sxx-<kebab>.tsx` يصدّر `Sxx_META` ويسجل في `src/scenes/index.ts`.
2. البيانات: `output/<slug>/scenes/Sxx-<kebab>/scene.json` + `preview.md`.
3. لا قيم صلبة: كل شيء من `theme.ts`.
4. المعاينة ثم الترجمة الناجحة قبل التسليم (راجع Pipeline 03).

---

## مكوّنات v2 الجديدة (Unit 2 — Motion Graphics Library)

الفهرس الآلي الكامل: `src/library/library.json` (يقرأه storyboard-architect
وmotion-designer قبل تصميم أي مشهد). الخمسة الجديدة:

### BarChart — أعمدة أفقية RTL
تنمو الأعمدة من اليمين بترتيب spring متتابع. للمقارنات الكمية (تركيز FSH/LH،
أعداد). حد أقصى 5 أعمدة — قسّم البيانات إن زادت.

```tsx
<BarChart domain="hormone" data={[
  { label: "FSH", value: 8, unit: "UI/L" },
  { label: "LH", value: 12, unit: "UI/L" },
]} />
```

### LineChart — منحنى يُرسم تدريجياً
stroke-dashoffset مع نقاط وومضات، وخط عتبة اختياري (مثل عتبة الإباضة).
لتطور الهرمونات والحرارة الزمنية. RTL: الزمن يتقدم من اليمين لليسار.

```tsx
<LineChart domain="hormone" points={[{x:"J1",y:2},{x:"J14",y:24}]}
  threshold={{ value: 15, label: "عتبة الإباضة" }} />
```

### ComparisonSplit — شاشة مقسومة RTL
«أ» يميناً (يُقرأ أولاً) و«ب» يساراً، كل جانب بلون نطاقه + شارة «مقابل»
في المنتصف. للنطفة/البويضة، قبل/بعد البلوغ.

```tsx
<ComparisonSplit
  a={{ title: "النطفة", points: ["...", "..."], domain: "genetics" }}
  b={{ title: "البويضة", points: ["...", "..."], domain: "genetics" }}
  vsLabel="مقابل" />
```

### KineticText — كاريوكي متزامن مع الصوت
يظلّل كل كلمة وقت نطقها فعلياً (من `voice/voice.json` → words[].start/end).
للتعاريف والمصطلحات الجديدة. نمطان معتمدان: underline (افتراضي) /
filled. القيمة القديمة "glow" تُقبل للتوافق الرجعي لكنها تؤول إلى
underline (v3.8 anti-slop: لا هالة نصية).

```tsx
import voiceData from "../../../../output/<slug>/voice/voice.json";
const s01 = voiceData.scenes.find(s => s.sceneId === "S01");
<KineticText words={s01.words} domain="biology" highlightStyle="underline" />
```

### TransitionStack — طبقات الانتقال
أربعة انتقالات معتمدة: `fade` / `slide` (RTL) / `zoom` / `wipe`.
القيمة القديمة "glow" (وميض هالة) تُقبل للتوافق لكنها تؤول إلى fondu
(v3.8 anti-slop). تُربط بحقلي `transitions.in/out` في storyboard.json،
والمساعد `afterTransition(delay)` يؤخر عناصر المشهد التالي نصف مدة الانتقال.

```tsx
<TransitionStack kind="slide" direction="out" />
```

## مكوّنات v2.1 الجديدة

### Timeline — محور زمني أفقي (جديد v2.1)
محور يتّجه يميناً ← يساراً (اتجاه القراءة العربية) برأس سهم، ومحطات تتنبض
نقاطها وتتناوب بطاقاتها فوق/تحت المحور، مع شارة قيمة زمنية لكل محطة.
للتسلسلات البيولوجية ذات المدد: تكوّن النطائف (0→64 يوماً)، الدورة الشهرية
(J1→J28)، مراحل الاستجابة المناعية. **لا تتجاوز 6 محطات** في مشهد واحد.

```tsx
<Timeline
  events={[
    { at: 0, label: "خلية جذرية", term: "Cellule souche", icon: "cell" },
    { at: 32, label: "منصفة II", term: "Spermatocyte II" },
    { at: 64, label: "نطفة ناضجة", term: "Spermatozoïde", icon: "sperm", domain: "biology" },
  ]}
  unit="يوم" domain="genetics" />
```

كل محطة تقبل `domain` خاصاً يلوّنها بلون نطاق مفهومها فوق لون المحور العام،
و`dir="ltr"` متاح للدروس الفرنسية/الإنجليزية.

---

## مكوّنات v2.2 الجديدة — الجيولوجيا والوراثة (حزمة v3.7)

ستة مكوّنات تفتح مجالين كاملين: **علوم الأرض** (السجل الجيولوجي، دورة
الصخور، العمود الطبقي) و**الوراثة البشرية والتطور** (الشجرة العائلية،
échiquier التهجين، الشجرة القرابية). كلها تقبل `rtl` (افتراضي true)
لدروس fr/en، و`domain` (جيولوجيا = geology افتراضياً هناك، وراثة =
genetics في الوراثية).

### GeoTimeline — السجل الجيولوجي (جديد v2.2)
شريط حقب يُكشف من الأقدم (يمين RTL) إلى الأحدث، مع عمركل حقبة بملايين
السنين (Ma) وأيقونتها. `proportional` يجعل عرض الحقبة متناسباً مع
مدتها الحقيقية (البريكيبي يهيمن — استعمله فقط عند التركيز عليه).

```tsx
<GeoTimeline
  eras={[
    { label: "البريكيبي", term: "Précambrien", myaStart: "4600", myaEnd: "541", icon: "mountain" },
    { label: "الباليوزيي", term: "Paléozoïque", myaStart: "541", myaEnd: "252", icon: "layers" },
    { label: "الميزوزيي", term: "Mésozoïque", myaStart: "252", myaEnd: "66", icon: "dna" },
    { label: "السينوزويي", term: "Cénozoïque", myaStart: "66", myaEnd: "0", icon: "sprout" },
  ]}
  domain="geology" />
```

### RockCycle — دورة الصخور (جديد v2.2)
ثلاث عقد على رؤوس مثلث وأسهم عمليات دائرية تُرسم تباعاً: تبريد، تجويف
وترسيب، تحول، انصهار (وبالاتجاه المعاكس). العقد والعمليات قابلة للتخصيص.

### StratColumn — العمود الطبقي (جديد v2.2)
طبقات تُكشف من الأسفل (الأقدم) إلى الأعلى مع أعمار جانبية، ومؤشر
`unconformityBelow` يرسم سطح عدم تواصل ( discontinuité) بخط متقطع
عند حدّ الطبقة المطلوبة — قراءة التسلسل والرسوب والتآكل.

### PedigreeChart — الشجرة العائلية (جديد v2.2)
أجيال في صفوف، مربعات/دوائر، معبأ = مصاب (✓)، منقّط = حامل، مع دليل
رموز مدمج. `individuals` + `unions` (زوجان وأبناؤهم) — النموذج: أمراض
مورثة عند التونسيين (drépanocytose، daltonisme).

```tsx
<PedigreeChart
  individuals={[
    { id: "g1", gen: 0, sex: "m", carrier: true },
    { id: "g2", gen: 0, sex: "f" },
    { id: "p1", gen: 1, sex: "m", carrier: true },
    { id: "p2", gen: 1, sex: "f", carrier: true },
    { id: "c1", gen: 2, sex: "f", affected: true, label: "مصابة" },
    { id: "c2", gen: 2, sex: "m" },
  ]}
  unions={[{ a: "g1", b: "g2", children: ["p1"] },
           { a: "p1", b: "p2", children: ["c1", "c2"] }]} />
```

### PunnettSquare — échiquier de croisement (جديد v2.2)
جدول التهجين الأحادي: أليلات الأبوين على الضلعين، الطرز تتكشف خلية
خلية، `highlight` يظلل الخلايا المطلوبة (مثلاً الطرز المرضي aa) و`caption`
يعرض النسبة (3/4 سليمة). الحروف LTR دائماً — رمز وراثي لاتيني حتى في
الدرس العربي.

### PhylogenyTree — الشجرة القرابية (جديد v2.2)
Cladogramme بفروع قائمة الزوايا يُرسم من الجذر، وشارات الخصائص
المشتقة على مواضع التفرع (الشعر، المشيمة، الفك...). مواقع العقد نسبية
(x, y ٪) يحددها storyboard-architect — الجذر يمين RTL.

---

## مكوّنات v2.3 الجديدة — نسيج الجينيريك

### HexLattice — نسيج سداسي للجينيريك (جديد v2.3)
شبكة سداسية منتظمة بخط رفيع (SVG pattern بلا صورة وأصل ثقيل) للوحات الجينيريك
وحدها (motif `hexLattice` من `config/storyboard.design.json`). الشفافية مسقوفة بـ
15٪ (`maxOpacity` الافتراضية) فتوقّع الخلفية دون أن تنافس النص؛ تنكشف وتختفي في
مدى إطارات قابل للضبط. بلا هالة، بلا تدرّج، بلا ظل (v3.8 anti-slop).

```tsx
<SceneShell texture={<HexLattice fadeOutAt={10} fadeOutFrames={18} />}>
  {/* المحتوى */}
</SceneShell>
```

| الخاصية | النوع | الدور |
|---|---|---|
| `radius` | number? | نصف قطر السداسي (px) — مقياس النسيج (افتراضي 54) |
| `color` | string? | لون الخط — من الثيم فقط (افتراضي `COLORS.text.primary`) |
| `maxOpacity` | number? | سقف الشفافية (افتراضي 0,15 — لا تتجاوز العتبة) |
| `strokeWidth` | number? | سماكة الخط (افتراضي 1,5) |
| `fadeInAt` / `fadeInFrames` | number? | بداية الظهور ومدته |
| `fadeOutAt` / `fadeOutFrames` | number? | بداية الاختفاء ومدته (18 في جينيريك S01) |

**التركيب**: يُمرَّر في خاصية `texture` في `SceneShell` ⇒ يُرسم فوق الخلفية
الكحلية وتحت المحتوى، بعرض الشاشة كاملاً.

### توسعات المكتبة في نفس الحزمة (توافق رجعي كامل)
| المكوّن | الإضافة | الاستعمال |
|---|---|---|
| `SceneShell` | `texture?: React.ReactNode` | نسيج خلفية (HexLattice/dnaHelix/circuit) تحت المحتوى |
| `SceneShell` | `dir: "rtl" \| "ltr"` | نقل الشارة والشعار المصغّر لدروس fr/en (AGENTS.md §7) |
| `AnimatedTitle` | `align: "left"` | محاذاة يسار لدروس fr/en مع خط سفلي يُرسم من اليسار |
| `AnimatedTitle` | `color`, `rise`, `underline`, `easing: "expo"`, `enterFrames` | عنوان بمنحنى الثيم ease-out-expo بلا ارتداد، بلا خط سفلي حين يحمل المشهد خطه الخاص |
| `TransitionStack` | `duration?: number` | مدة انتقال مخصّصة (8 إطارات لخروج الجينيريك بدل 44) |
| `theme.ts` | `EASING` | منحنى ease-out-expo الرسمي جاهزاً لـ `interpolate({ easing })` |
| `LowerThird` | `side?: "right" \| "left"` | ارتساء الشريط السفلي: يمين للعربية، يسار لدروس fr/en |
| `QuizCard` | `dir`, `letters[]`, `explanation` | سؤال LTR بأحرف A/B/C وتفسير يظهر بعد الكشف |
| `EndCard` | `dir`, `nextLessonLabel`, `footer` | خاتمة LTR ببادئة «La suite :» وسطر مشاركة |
| `CounterStat` | `groupThousands?: boolean` | إيقاف فصل الآلاف (السنوات الميلادية، الرموز المتصلة) |


## مكوّنات v3.8 الجديدة — مؤثرات الحركة (Motion Effects)

أربع بدائيات حركة قابلة لإعادة الاستخدام، مبنية على منحنى الثيم الوحيد
`ease-out-expo` وتتابع `STAGGER` الرسمي. كلها حتمية (frame-based) بلا ارتداد
وبلا نبض وبلا هالة — متوافقة مع قواعد v3.8 anti-slop.

### FadeSlide — دخول بظهور وانزلاق
يغلف أي عنصر فيجعله يدخل بظهور + انزلاق من اتجاه محدد ثم يثبت.

```tsx
<FadeSlide direction="up" delay={10} distance={36}>
  <CalloutBadge text="ملاحظة مهمة" tone="info" />
</FadeSlide>
```

| الخاصية | النوع | الدور |
|---|---|---|
| `direction` | up/down/left/right | اتجاه الانزلاق (افتراضي up) |
| `delay` / `duration` | number? | تأخير ومدة الدخول بالإطارات |
| `distance` | number? | مسافة الانزلاق px (افتراضي 36) |

### StaggerReveal — كشف متتابع لقائمة
يكشف أبناءه واحداً تلو الآخر بنفس منحنى الدخول مع فاصل `STAGGER` (6 إطارات).

```tsx
<StaggerReveal gap={18} delay={8}>
  <div>الخطوة 1</div>
  <div>الخطوة 2</div>
  <div>الخطوة 3</div>
</StaggerReveal>
```

| الخاصية | النوع | الدور |
|---|---|---|
| `stagger` | number? | الفاصل بين العناصر (افتراضي STAGGER) |
| `layout` | column/row | ترتيب العناصر |
| `gap` | number? | المسافة بين العناصر |

### TypewriterText — كشف نص حرفاً بحرف
يكشف النص تدريجياً بشكل حتمي (حسب الإطار) — بلا مؤشر وامض ولا حلقة.

```tsx
<TypewriterText text="الخصية غدة مزدوجة الوظيفة" delay={12} framesPerChar={2} dir="rtl" />
```

| الخاصية | النوع | الدور |
|---|---|---|
| `framesPerChar` | number? | سرعة الكتابة (إطارات لكل حرف) |
| `font` | heading/body | عائلة الخط |
| `dir` | rtl/ltr | اتجاه النص |

### DrawHighlight — تمييز مسطح خلف النص
يرسم أشرطة تمييز مسطحة خلف المحتوى مرة واحدة ثم يثبت (أسلوب marker تحريري).

```tsx
<DrawHighlight domain="biology" delay={20}>
  <span style={{ fontFamily: FONTS.heading, fontSize: 48 }}>مفهوم مفتاحي</span>
</DrawHighlight>
```

| الخاصية | النوع | الدور |
|---|---|---|
| `color` / `domain` | string? | لون التمييز (من الثيم) |
| `opacity` | number? | شفافية الأشرطة (افتراضي 0.22، محافظة) |
| `origin` | left/right/center | اتجاه الرسم |
---

# الفهرس الآلي

<!-- AUTO-INDEX:START — يولد آلياً بـ npm run docs؛ لا تعدل يدوياً -->
_آخر توليد: 2026-12-15 — إصدار الفهرس 2.6.0 (54 مكوّناً)_

## المكوّنات حسب الفئة

| المكوّن | الفئة | الملف | الاستعمال |
|---|---|---|---|
| AnimatedTitle | عناوين | `src/components/AnimatedTitle.tsx` | عنوان مشهد أو درس بانزلاق وارتداد + خط سفلي متدرج |
| ChapterCard | عناوين | `src/components/ChapterCard.tsx` | فاصل فصل جديد برقم الفصل وأيقونة نطاقه |
| LowerThird | عناوين | `src/components/LowerThird.tsx` | شريط سفلي لتعريف مفهوم أو مرجع أثناء الشرح |
| TypewriterText | عناوين | `src/components/TypewriterText.tsx` | كشف تدريجي للنص حرفا حرفا (تعريف أو مصطلح مفتاحي) بلا مؤشر وامض **جديد v2.3.0** |
| SmartArrow | مخططات وتسميات | `src/components/SmartArrow.tsx` | سهم من نقطة إلى نقطة مع تسمية — يشير يساراً في التسلسلات RTL |
| DiagramLabel | مخططات وتسميات | `src/components/DiagramLabel.tsx` | تسمية مع خط استدلال على عنصر تخطيطي |
| CalloutBadge | مخططات وتسميات | `src/components/CalloutBadge.tsx` | شارة توضيحية بنبرة (info/success/warning/danger) |
| CounterStat | مخططات وتسميات | `src/components/CounterStat.tsx` | إحصائية بعدّاد متصاعد وتوهج رقمي |
| FormulaCard | مخططات وتسميات | `src/components/FormulaCard.tsx` | معادلة/قانون يُكشف تدريجياً على بطاقة زجاجية |
| QuizCard | مخططات وتسميات | `src/components/QuizCard.tsx` | سؤال تقييمي مصغر مع خيارات تظهر تباعاً |
| Timeline | مخططات وتسميات | `src/components/Timeline.tsx` | محور زمني أفقي بمحطات متتابعة (رأسه يميناً) — تكوّن النطائف 64 يوماً، الدورة الشهرية، مراحل الاستجابة المناعية **جديد v2.1** |
| GeoTimeline | مخططات وتسميات | `src/components/GeoTimeline.tsx` | السجل الجيولوجي: حقب متتابعة بملايين السنين — الأقدم يميناً (RTL)، يُكشف حقبة حقبة **جديد v2.2** |
| RockCycle | مخططات وتسميات | `src/components/RockCycle.tsx` | دورة الصخور: نارية/رسوبية/تحولية على رؤوس مثلث وأسهم عمليات دائرية **جديد v2.2** |
| StratColumn | مخططات وتسميات | `src/components/StratColumn.tsx` | العمود الطبقي: طبقات تكشف من الأسفل (الأقدم) مع أعمار جانبية وسطح عدم توافق اختياري **جديد v2.2** |
| PedigreeChart | مخططات وتسميات | `src/components/PedigreeChart.tsx` | الشجرة العائلية: مربعات/دوائر بأجيال ووصلات زواج ونسل — أمراض مورثة وحاملون **جديد v2.2** |
| PunnettSquare | مخططات وتسميات | `src/components/PunnettSquare.tsx` | échiquier de croisement: جدول تهجين أحادي يتكشف خلية خلية مع تظليل النتيجة **جديد v2.2** |
| PhylogenyTree | مخططات وتسميات | `src/components/PhylogenyTree.tsx` | الشجرة القرابية (cladogramme): فروع قائمة الزوايا تُرسم من الجذر مع شارات الخصائص المشتقة **جديد v2.2** |
| DrawHighlight | مخططات وتسميات | `src/components/DrawHighlight.tsx` | تظليل مسطح خلف المحتوى يُرسم مرة واحدة (تأثير قلم تعليمي) — بلا توهج ولا حلقة **جديد v2.3.0** |
| BadgePanel | مخططات وتسميات | `src/components/BadgePanel.tsx` | بطاقة شعار البرنامج الرسمي: خلفية Navy 85 معتمة + ملف Orange 30 + Fanion Orange 100 + نص أبيض (الخطة 2) **جديد v2.4.0** |
| FlowArrow | مخططات وتسميات | `src/components/FlowArrow.tsx` | سهم منحني Orange 100 يُرسم ease-out-expo مع رأس سهم عند الوصول — بلا ارتداد ولا نبضة (الخطة 4) **جديد v2.4.0** |
| ComparisonSplit | مقارنات | `src/components/ComparisonSplit.tsx` | شاشة مقسومة: «أ» يميناً مقابل «ب» يساراً — نطفة/بويضة، قبل/بعد البلوغ **جديد v2.0** |
| BarChart | رسوم بيانية | `src/components/BarChart.tsx` | أعمدة أفقية تنمو من اليمين — تركيز FSH/LH، أعداد، مقارنات كمية (≤5 أعمدة) **جديد v2.0** |
| LineChart | رسوم بيانية | `src/components/LineChart.tsx` | منحنى يُرسم تدريجياً مع عتبة اختيارية — تطور هرمون، منحنى حرارة **جديد v2.0** |
| KineticText | تزامن صوتي | `src/components/KineticText.tsx` | كاريوكي كلمة-بكلمة للتعاريف — يقرأ توقيتاته من voice/sync.json **جديد v2.0** |
| SceneShell | هيكل وخواتم | `src/components/SceneShell.tsx` | الهيكل الجامع لكل مشهد: خلفية + شريط تقدم + أزرار الفصول |
| HexLattice | هيكل وخواتم | `src/components/HexLattice.tsx` | خلفية جينيريك بنسيج سداسي (motif hexLattice) — شفافية ≤ 15٪ واختفاء في مدى مضبوط **جديد v2.3.0** |
| SummaryMap | هيكل وخواتم | `src/components/SummaryMap.tsx` | خريطة ذهنية لملخص الدرس قبل الخاتمة |
| EndCard | هيكل وخواتم | `src/components/EndCard.tsx` | خاتمة وCTA (اشتراك/الدرس التالي) |
| CTAPill | هيكل وخواتم | `src/components/CTAPill.tsx` | Pastille piena Orange 100 مع نص Navy 100 — زر الاتصال_call_to_action النهائي (الخطة 6) **جديد v2.4.0** |
| TransitionStack | انتقالات | `src/components/TransitionStack.tsx` | طبقة انتقال: fade / slide(RTL) / zoom / wipe / glow — تُربط بـ transitions.in/out في storyboard.json **جديد v2.0** |
| FadeSlide | انتقالات | `src/components/FadeSlide.tsx` | دخول موحد: تلاشٍ وانزلاق بحركة ease-out-expo لبلوك أو بطاقة **جديد v2.3.0** |
| StaggerReveal | انتقالات | `src/components/StaggerReveal.tsx` | كشف متتال لقائمة عناصر بالتأخير الرسمي — خطوات وبطاقات وشرائح **جديد v2.3.0** |
| Icon | وسائط | `src/components/Icon.tsx` | أيقونة من كتالوج assets/icons (بذرة ثابتة للعد والتناسق) |
| FadeSlide | effects | `src/components/FadeSlide.tsx` | دخول عنصر بظهور + انزلاق (أعلى/أسفل/يسار/يمين) بمنحنى ease-out-expo — بديل نظيف لكل ظهور يدوي |
| StaggerReveal | effects | `src/components/StaggerReveal.tsx` | كشف قائمة عناصر بتتابع STAGGER الرسمي (خطوات، نقاط، بطاقات) — دخول واحد ثم ثبات |
| TypewriterText | effects | `src/components/TypewriterText.tsx` | كشف نص حرفاً بحرف بشكل حتمي (بلا مؤشر وامض) — لتعريف أو مصطلح مفتاحي |
| DrawHighlight | effects | `src/components/DrawHighlight.tsx` | تمييز مسطح يُرسم خلف النص مرة واحدة ثم يثبت (marker تحريري) — بلا هالة ولا تدرج |
| ChipRow | motifs | `src/components/ChipRow.tsx` | Rangée de puces révélées avec le suivi officiel — vocabulaire, piliers, annonces **جديد v2.4.0** |
| ScoreCard | motifs | `src/components/ScoreCard.tsx` | Carte de résultat / récapitulatif : titre, points avec puce d'accent et chiffre-clé (plan 5 synthèse) **جديد v2.4.0** |
| Circuit | motifs | `src/components/Circuit.tsx` | Tracé circuit qui s'illumine nœud par nœud (plan 1, générique) — dernier nœud Orange 100 sur la coiffe de diplômé **جديد v2.6.0** |
| Characters | motifs | `src/components/Characters.tsx` | Duo stylisé (enseignante-élève) en aplats, cluster latéral des accroches **جديد v2.6.0** |
| ChatBubbles | motifs | `src/components/ChatBubbles.tsx` | Bulle de dialogue plate (réponse tuteur IA), texte blanc sur Navy 85 **جديد v2.6.0** |
| MicroCamera | motifs | `src/components/MicroCamera.tsx` | Wrapper zoom lent (Ken Burns ≤ 110 %, ease-out-expo) pour scruter un détail d'un visuel **جديد v2.6.0** |
| TracePath | Mouvement | `src/components/TracePath.tsx` | رسم مسار SVG تدريجيا بمزامنة مع الصوت — مسارات وعمليات وحدود (v3.9) **جديد v2.5.0** |
| NodeFlow | Mouvement | `src/components/NodeFlow.tsx` | محطات مرقمة تتفعل بالتتابع على إيقاع الكلمات — مسارات وخطوات (v3.9) **جديد v2.5.0** |
| ChapterRail | Mouvement | `src/components/ChapterRail.tsx` | شريط تقدم فصول ثابت أعلى المشهد — مقاطع وتعبئة حسب التقدم (v3.9) **جديد v2.5.0** |
| KineticTitle | Mouvement | `src/components/KineticTitle.tsx` | عنوان يُبنى كلمة كلمة بتتابع رسمي مع خط سفلي مرسوم (v3.9) **جديد v2.5.0** |
| ThresholdGauge | Mouvement | `src/components/ThresholdGauge.tsx` | مقياس عمودي متحرك للعتبات والقياسات — عدّاد وتعبئة وعلامة عتبة (v3.9) **جديد v2.5.0** |
| LabShell | scienceLab | `src/components/LabShell.tsx` | conteneur de scène clair du profil: paillasse #EDF4F1 + filet de réflexion + pastille chapitre + progression support (v1 profil) **جديد v2.6.0** |
| LeaderLabel | scienceLab | `src/components/LeaderLabel.tsx` | label nu sur ligne de rappel tracée 0,3 s — point d'ancrage, texte Atkinson 700, active = magenta (règle du changement) **جديد v2.6.0** |
| MeasurementCallout | scienceLab | `src/components/MeasurementCallout.tsx` | crochet de mesure tracé du ménisque au trait + valeur qui s'écrit avec chiffres significatifs (« 25.0 mL ») **جديد v2.6.0** |
| IndicatorVial | scienceLab | `src/components/IndicatorVial.tsx` | bécher vecteur: contour ink tracé 0,8 s + ménisque + virage d'indicateur vers magenta + goutte + graduations **جديد v2.6.0** |
| MoleculeInset | scienceLab | `src/components/MoleculeInset.tsx` | inset circulaire ball-and-stick avec rotation y (projection cos), couleurs CPK strictes, bâtons 0,24 du diamètre **جديد v2.6.0** |
| SpeedBadge | scienceLab | `src/components/SpeedBadge.tsx` | pastille mono de vitesse (« ×8 ») obligatoire sur tout footage accéléré du profil **جديد v2.6.0** |

## المشاهد المسجلة في جذر Remotion

| المعرّف | الوصف |
|---|---|
| `EduaiDemo` | مشهد تجريبي (20 ث) يستعرض كل مكونات المكتبة في سياق درس الوظيفة التناسلية |
| `EduaiStories` | معرض المكوّنات: كل مكوّن في قطاع مستقل ببطاقة تعريف — بديل Storybook داخل بيئة Remotion نفسها |
| `SoiNonSoi` | درس brand-standard كامل (121 ث): الذات واللاذات — 22 لوحة، ألوان الشارة حصراً، أدا تونسي + موسيقى العلامة في الإتقان |
| `MotionPrimitivesDemo` | Demo des primitives motion v3.9 (10 s) : KineticTitle, NodeFlow, TracePath, ThresholdGauge, ChapterRail persistant |
| `MotionModernDemo` | Variante moderne/réaliste des primitives v3.9 (10 s) : fond dégradé navy, halo radial doux, cartes verre dépoli, ombres douces, transitions par mise au point |
| `ScienceLabDemo` | Démo du profil alternatif Science Lab (10 s) : paillasse claire, appareillage étiqueté, virage d'indicateur, appel de mesure, inset molécule CPK |
<!-- AUTO-INDEX:END -->


---

## Primitives de mouvement (v3.9)

Charte motion EDUAI — chaque effet porte une information synchronisée à la voix off (détail : `config/storyboard.design.json → motionPrimitives`) :

- **TracePath** — trajet SVG qui se dessine au rythme des mots ;
- **NodeFlow** — stations numérotées activées aux mots (`delays` absolus depuis `voice.json`) ;
- **ChapterRail** — rail de chapitres persistant (segments + progression) ;
- **KineticTitle** — titre construit mot à mot, filet orange tracé ;
- **ThresholdGauge** — jauge de seuil animée (compteur + remplissage + trait de seuil) ;
- **ComparisonSplit** — props `delayB` (retard du côté b) et `dir` (ltr/rtl) depuis v3.9 ;
- **ChipRow** — prop `delays` (onsets absolus par puce) depuis v3.9 ;
- **TransitionStack** — fondu « out » relatif à la fin de scène depuis le correctif du 15/12 (compatible `<Sequence>` et plein écran).

Règle de tenue : aucun maintien statique > 2,5 s sans mouvement secondaire.
