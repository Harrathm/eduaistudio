# Pipeline 02 — السيناريو والستوري بورد (Storyboard Generator)

## الهدف

تحويل `lesson.json` إلى خطة إنتاج تنفيذية موقّتة بالكامل مع سكريبت صوتي وجاهز للتحقق من الاستمرارية بين المشاهد.

## المدخلات → المخرجات

| المدخل | المخرج |
|---|---|
| `output/<slug>/lesson.json` | `storyboard.json` + `storyboard.preview.md` + `voiceover.md` |
| `output/<slug>/brief.json` | `continuity_graph.json` + `continuity_report.md` (عبر محرك الاستمرارية) |

المسؤول: `storyboard-architect`. **السياق المطلوب تمريره للوكيل (v3.6 + C3)**:
`brief.json` المولّد بـ `python scripts/plan_brief.py output/<slug>` (wpm، النوافذ،
الميزانيات، ثوابت الحركة، اللغة والاتجاه) + `schemas/storyboard.schema.json` +
`docs/exemplar-storyboard-min.json` كشكل مرجعي مصغّر. **لا تمرر video.properties.json
ولا المثال الكامل إلا عند شك حقيقي — راجع AGENTS.md §11.**

**المدخلات الجديدة C3 (إلزامية):**
- `output/<slug>/narrative_architecture.md` — fil conducteur، دور كل مشهد، ثلاثة
  أسئلة سردية، عقود الانتقال.
- `output/<slug>/curriculum_blueprint.md` و `output/<slug>/pedagogical_blueprint.md`
  (أو `blueprint_compact.md` في وضع brand-standard المضغوط).

## قاعدة التوقيت (تُطبق حرفياً)

```
مدة_المشهد = round_0.5( الكلمات ÷ wpm × 60 + 1.5 )
wpm = 130 عربي | 150 فرنسي/إنجليزي (language.presets — v2.4)
```

- مثال محسوب (عربي): 95 كلمة → 95÷130×60+1.5 = 45.35 → **45.5 ث**
- حدود المشاهد ونوافذ اللوحات وميزانيات الكلمات لكل صيغة: `brief.json → format`
  (المصدر الأصلي: `config/video.properties.json → storyboardFormats`).
- تحقق دائماً: `python scripts/validate.py output/<slug>/storyboard.json`

## لغة الدرس (v2.4)

- انقل `lesson.json.language` (ar/fr/en — الافتراضي ar) إلى `voiceoverLanguage`
  في الستوري بورد، واكتب النصوص في `voiceover.<lang>` و`onScreenText.<lang>` بنفس اللغة.
- الاتجاه: RTL للعربية، LTR للفرنسية والإنجليزية — القواعد الكاملة AGENTS.md §7.

## صيغتا الستوري بورد (v3.1.0)

- **`brand-standard` (الافتراضي)**: 6 لوحات (جينيريك ≤3 ث / hook / فصل سياق /
  فصل آلية / تركيب / خاتمة CTA ≈ 2:00) — نوافذ كل لوحة ووصفها البصري في
  `brief.json → format.plans` ولا تُعاد كتابتها هنا.
- **`lesson-full` (بطلب صريح)**: 6-8 د — Hook 8-12 ث، أهداف، فصول، Quiz، ملخص، خاتمة.
- قواعد brand-standard: كل مشهد يحمل `plan` (1-6) متصاعدة تحترم نوافذها ±1 ث؛
  مشاهد داخلية 2.5-6 ث على إيقاع القطع؛ بلا quiz؛ Blender ≤ مشهد واحد.

## حقول الاستمرارية الإلزامية (v3.9 — EDUAI Continuity Engine)

يجب أن يحمل كل مشهد في الستوري بورد الحقول التالية:

| الحقل | الوصف |
|-------|-------|
| `learning_objective` | الهدف التعليمي الدقيق لهذا المشهد |
| `scientific_concepts` | المفاهيم العلمية المرتبطة بـ lesson.json → concepts/facts |
| `prerequisites` | معرفات مشاهد Sxx السابقة التي يعتمد عليها هذا المشهد |
| `incoming_context` | ما يستلمه المشهد من المشهد السابق |
| `outgoing_context` | ما ينقله المشهد للمشهد التالي |
| `continuity_constraints` | قائمة القيود (scientific/pedagogical/narrative/visual/temporal) |
| `transitions.in_justification` | تبرير سردي للانتقال الداخلى |
| `transitions.out_justification` | تبرير سردي للانتقال الخارجى |

## ثلاث أسئلة سردية لكل مشهد

قبل اعتماد أي مشهد، يجب أن يجيب بوضوح على الأسئلة الثلاثة:

1. لماذا تظهر هذه scène الآن؟
2. ما الرابط بين هذه сцène والسابقة؟
3. ما المعلومات التي تُعدّ للسقène التالية؟

## الخطوات

1. المدير يولّد `brief.json` ثم يوزع المهمة بتمرير: مسار brief.json + مسار lesson.json +
   المخطط + الشكل المرجعي المصغّر.
2. الوكيل يقرأ `narrative_architecture.md` (+ blueprints pedagوجية في وضع مضغوط)
   ويستخرج دور كل مشهد، المفاهيم، والانتقالات.
3. الوكيل يبني المشاهد بكل الحقول الإلزامية من `schemas/storyboard.schema.json`
   (+ `format` أعلى الملف و`plan` لكل مشهد في brand-standard + حقول الاستمرارية).
4. **إضافات C3 لكل مشهد**: `narration` (السرد الشفوي)، `notions` (المفاهيم Cxx),
   `lienPrecedent` (الرابط بالسابقة)، `preparationsuivant` (إعداد التالية)،
   `transitions.in_justification` / `out_justification` (تبرير الانتقال)،
   `visualRefs` (مراجع مرئية من البible البصرية).
5. الوكيل يكتب `storyboard.preview.md` وفق `templates/storyboard.preview.md`
   و`voiceover.md` وفق `templates/voiceover.md`.
6. التحقق الآلي: `python scripts/validate.py output/<slug>/storyboard.json`.
7. **محرك الاستمرارية**: `python scripts/continuity_engine.py output/<slug>/storyboard.json`
   — يجب ألا يحتوي الرسم البياني على دوائر، وأن يكون incoming_context متسقاً مع outgoing_context.
8. **بوابة موافقة المستخدم**: الجدول الزمني + Hook + «أعتمد»
   أو تعديل مشهد بالرقم. أي تعديل يعاد مساره للمشهد المعني فقط.

## بوابة الخروج

- [ ] validate.py ناجح (المدد متصلة، المجاميع صحيحة، Blender ≤ 1، الجينيريك ≤ 3 ث)
- [ ] لا مشهد بلا visualDescription تنفيذي واضح
- [ ] كل مشهد يحمل حقول الاستمرارية (learning_objective، prerequisites، incoming_context، outgoing_context)
- [ ] محرك الاستمرارية نجح (لا دوائر، لا حقائق غير موثقة، سياق متوازن)
- [ ] المستخدم اعتمد كتابياً في المحادثة
- [ ] قائمة التصدير (اللغة/الخطوط/البنفسجي الممنوع/التباين/ease-out-expo) آلية في
      `scripts/brand_check.py` + `video.properties.json → storyboardFormats.<fmt>.exportChecklist`

## أعطال شائعة

| العرض | الحل |
|-------|------|
| مشهد يتجاوز نافذة لوحته | أعد توزيع المشاهد الداخلية على إيقاع القطع 3-5 ث |
| مشهد 50+ ثانية | قسّمه مشهدين وأعد ترقيم ما يليه |
| كلمات أقل من ميزانية الصيغة | وسّع شرح المفاهيم الصعبة، لا حشواً |
| ترقيم غير متسلسل / لوحة تتراجع | أعد الترقيم S01..Sxx وplan 1..6 قبل أي بناء |
| حقيقة في factsUsed غير موجودة في lesson.json | أضف الحقيقة إلى lesson.json أو أزِلها من المشهد |
| مشهد له prerequisites بلا incoming_context | أضف incoming_context يصف ما يستلمه من المشهد السابق |
| انتقال fade/fade دون تبرير | أضف in_justification و out_justification أوغيّر نوع الانتقال |
| دورة في الرسم البياني للاعتماديات | أعد ترتيب prerequisites لإزالة الدورة |
