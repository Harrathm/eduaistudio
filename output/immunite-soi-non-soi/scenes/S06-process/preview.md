# S06 — رد التلحم (agglutination)

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim (Manim Community v0.22.1، عبر `python -m manim`) |
| الفصل | العلامات الجزيئية للذات في الدم — نظام ABO |
| المدة المطلوبة | 23.0 ث (690 إطاراً @30fps) |
| **المدة الفعلية المقاسة** | **22.999 ث** (`ffprobe`, معاينة `-ql` 480p15 → `S06ProcessScene.mp4`) — ضمن ±1 ث |
| الانتقال | fade ← في / fade ← خارج |
| الحالة | previewed |

## التسلسل الزمني الفعلي (RTL — العنصر الأول يميناً)

1. **المرحلة 1 — كريات حمراء حرة تسبح:** عنوان `Cairo` + سطر قاعدة «التلحم: مستضد + ضد مقابل»، وعاء دموي،
   `LaggedStart` لـ 8 كريات حمراء (hématies) من اليمين (`rtl_row`)، سباحة حرة `Wiggle`. التسمية: «كريات حمراء حرة تسبح».
2. **المرحلة 2 — اللقاء:** التسمية «مستضد المتبرع يلتقي بالضد المقابل لدى المستقبل»؛
   `LaggedStart` لمستضدات التلحم (**مستضد التلحم / agglutinogène**، `THEME.primary`) على الكريات المتبرعة (4 يميناً)،
   ثم `LaggedStart` لأجسام مضادة بشكل **Y** (**ضد مقابل / agglutinine anti-A / anti-B**، `THEME.warning`، «مفتاح»)؛
   ورقة توضيحية RTL بخط `Tajawal` (`term_label`)؛ ثم الأضداد ترتبط بمستضداتها المقابلة (`LaggedStart`).
3. **المرحلة 3 — التجاذب + التكتل كالفيلكروف:** التسمية «تتكتل الكريات في كتل حبيبية»؛
   `LaggedStart` للكريات المتلاحمة (مع مستضداتها وأضدادها) نحو عقدة حبيبية 2×2؛
   **`Circumscribe` على أول عقدة تكتل** (`THEME.secondary`)؛
   العبارة الكاملة (12 كلمة): «تتجاذب الكريات وتتكتل كالفيلكروف في عقدة حبيبية تعطّل الدورة وقد تكون مميتة».
4. **التصور الخاطئ الشائع → التصحيح (warning → success):**
   - شارة `glass_card` بلون `THEME.warning`: «خطأ شائع: التلحم يحدث بسبب أجسام المتبرع»؛
   - شارة `glass_card` بلون `THEME.secondary` (success، 12 كلمة): «التلحم لا يحدث بسبب أجسام المتبرع بل لقاء مستضدات المتبرع بأضداد المستقبل».
5. **إخراج نظيف:** `FadeOut` للكل + تنفّس بصري (`FINAL_WAIT = 6.1` لضبط المدة على 23.0 ث).

## الوصف البصري (من storyboard S06)
تسلسل آلية تحريكية Manim: كريات حمراء حرة تسبح، ثم مستضد التلحم (علامة صغيرة ملونة) على كرية المتبرع يلتقي ضده المقابل
(مفتاح) في دم غير متوافق، فتتجاذب الكريات وتتكتل كالفيلكروف في عقدة حبيبية مانعة للدورة.

## النص على الشاشة
> التلحم: مستضد + ضد مقابل

المصطلحات الفرنسية عند أول ورود: **agglutination** (التلحم)، **agglutinogène** (مستضد التلحم)،
**agglutinine** anti-A / anti-B (ضد مقابل). المصدر يذكر أيضاً **hémagglutination** (تلحم الدم) في التعليق الصوتي.

## التعليق الصوتي (من storyboard S06 — للمزامنة لاحقاً)
> عند لقاء مستضد التلحم لدى المتبرع مع ضده المقابل في دم المستقبل. تتكتل الكريات الحمراء في كتل حبيبية. هذا هو التلحم (agglutination)،
> أو تلحم الدم (hémagglutination). التكتلات تعطل الدورة الدموية، وقد تكون مميتة. الخطأ الشائع أن التلحم يحدث بسبب أجسام المتبرع؛
> الحقيقة أنه عند اللقاء لدى المستقبل. (47 كلمة → 23.0 ث عند 130 ك/دقيقة)

## العناصر
- مكوّنات: `engines/manim/templates/process_scene.py` (نمط الآليات المتسلسلة)، شارة warning→success (مقابل `CalloutBadge`)؛
  `EduaiScene.title` / `rtl_row` / `term_label` / `glass_card` / `THEME`.
- أيقونات: —
- أصول U7 المستعملة: — (لا يوجد أصل مُحقّق لهذا المحتوى؛ فحص `python scripts/library.py list`).

## التشغيل
```bash
# معاينة سريعة (من جذر المشروع) — الأمر المخزّن في scene.json → previewCommand
python -m manim -ql --media_dir output/immunite-soi-non-soi/render/media output/immunite-soi-non-soi/scenes/S06-process/scene.py S06ProcessScene
# تصدير نهائي — scene.json → renderCommand
python -m manim -qh --format=mp4 --media_dir output/immunite-soi-non-soi/render/media output/immunite-soi-non-soi/scenes/S06-process/scene.py S06ProcessScene
```
مسار المعاينة المولّدة: `output/immunite-soi-non-soi/render/media/videos/scene/480p15/S06ProcessScene.mp4`

## التحقق من الطباعة (RTL + خطوط، لا مربعات)
- العربية `Tajawal` (المتون/التسميات)، العناوين `Cairo`؛ الخلفية كحلية `THEME.bg`؛ لا `#hex` في الكود؛ لا LaTeX.
- المصطلح الفرنسي بين قوسين عند أول ورود؛ الأرقام اللاتينية. ترتيب RTL: `rtl_row` + محاذاة يمينية.
- فحص برمجي: الخطان مثبتان على النظام (`fc-list` يرى `Cairo`/`Tajawal` تحت `C:\Users\fuji\AppData\Local\Microsoft\Windows\Fonts`)،
  واختبار تمييز الخط بالتصيير يُظهر أن الإخراج بـ`Tajawal`/`Cairo` يختلف عن خط غير موجود وهو متكرر حتمياً، ولا تحذيرات خط من Manim/Pango.
- ملاحظة صريحة: هذا النموذج لا يدعم قراءة الصور؛ لم يُجرَ فحص بصري بالبكسل للتأكد من عدم وجود «مربعات tofu»؛
  التحقق أعلاه برمجي فقط. **إن ظهرت مربعات عند العرض: الخط غير مثبت على النظام — أبلغ المدير، لا يُسلَّم مشهد بخط مكسور.**

## ما يتطلب مراجعة علمية خاصة (scientific-reviewer)
- **تبسيط تعليمي مُعلَن:** مستضد واحد لكل كرية + ضد واحد مقابل لكل مستضد لإظهار التلاحم؛ التلحم الحقيقي **متعدد التكافؤ (multivalent)**
  بربط متقاطع (cross-linking) بين عدة كريات وعدة أجسام مضادة؛ لا يُدّعى تفصيل الربط الكيميائي.
- **التصحيح الإلزامي** مطبَّق بدقة: التلحم لا يحدث بسبب أجسام المتبرع، بل عند لقاء **مستضدات المتبرع** بـ**أضداد المستقبل المقابلة**
  (agglutinine anti-A / anti-B ↔ agglutinogène A / B؛ lesson.json → misconceptions؛ F13 قاعدة النقل الدموي).
- العقدة الحبيبية 2×2 وتباعد التكتل **تخطيط توضيحي ليس بمقياس**؛ لون الكريات `THEME.danger` (وردي-أحمر) لا لون دم حرفي.
- «كالفيلكروف» مصطلح من مصدر الستوري بورد؛ راجع المراجع العلمي لصياغة «كالعناقيد/كالفراولة» إن أراد الاستوديو.
- **hémagglutination** مذكور في التعليق الصوتي من المصدر وفي lesson.json keyTerms، لكنه ليس ضمن نص الشاشة الإلزامي (onScreenText.terms) لاحترام حد 12 كلمة.
- لا حقائق رقمية جديدة؛ كل شيء مطابق لـ lesson.json / storyboard S06 (factsUsed فارغ في الستوري بورد).
- مدة التكوّن، نسب Rh، جدول ABO... غير مطروحة هنا (خارج نطاق S06).

## القيود التقنية
- `manim` CLI غير موجود على PATH؛ استُخدم `python -m manim` (Manim CE 0.22.1). لا حزم جديدة. لا `eduai_style.py`/قوالب مشتركة مُعدَّلة.
- المشهد المؤقت في `scene.py` (السقالة المولّدة) كان يشير إلى `eduai_colors` غير موجود ويُخطئ في `sys.path`؛ أُعيدت كتابته نظيفاً
  (`EduaiScene`, `THEME`, `FONT_HEADING`, `FONT_BODY`, `sys.path...parents[4]/engines/manim`).
- `Circumscribe` يُطبع في السجل «Circumscribe(Group)» (يرث `AnimationGroup`) — يرسم إطار `SurroundingRectangle` حول أول عقدة فعلياً.
- `self.wait` لا يقبل 0 في CE 0.22.1؛ حشو المدة مشروط `if FINAL_WAIT > 0`.
- حشو المدة `FINAL_WAIT = 6.1` مضبوط تجريبياً للوصول إلى 23.0 ث؛ الطول الحرفي للنص لا يؤثر على التوقيت.

## الأمر الدقيق للتصدير النهائي (مخزّن في scene.json → renderCommand)
`python -m manim -qh --format=mp4 --media_dir output/immunite-soi-non-soi/render/media output/immunite-soi-non-soi/scenes/S06-process/scene.py S06ProcessScene`
ثم الناتج → `render/scenes/S06.mp4`. التصدير النهائي يجريه render-engineer.

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً (3 مراحل + warning→success + Circumscribe + LaggedStart + RTL)
- [x] المدة مطابقة ±1 ث (22.999 ث مقاس)
- [x] النص RTL ومحاذاته يمينية؛ Tajawal/Cairo؛ المصطلح الفرنسي عند أول ورود
- [x] لا ألوان صلبة؛ THEME فقط
- [x] `python scripts/validate.py scene.json` ناجح
- [x] المعاينة تعمل (previewCommand، `python -m manim -ql`)
- [ ] التباين ≥ 4.5:1 — فحص بصري لاحق من scientific-reviewer (لا قراءة صور في هذا النموذج)
- [ ] مراجعة علمية نهائية من scientific-reviewer
