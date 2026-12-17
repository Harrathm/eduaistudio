# CHANGELOG — EDUAI Motion Studio

كل التغييرات الموثقة للمشروع. الإصدارات تتبع SemVer، والمعرّف المرجعي في
`config/studio.properties.json`.

## [3.9.0] — 2026-12-13 — «الوكيل العميق»: استوديو يوحّد عقله ويحسّن نفسه ويكتب مراجعه ويقرأ كتبه

> الطلب: «أريد إضافة deep agent يحلل أداء الأداة ويطورها ويحسن منتجات
> الوكلاء واحداً واحداً والفيديوهات المنتجة وخاصة الموشن غرافيك والصور
> ثلاثية الأبعاد والمصحح العلمي، ووكيل ينتج مرجعاً أكاديمياً ينشر PDF
> في صفحة فيسبوك EDUAI Learning، وأداة تحول الكتب المدرسية الممسوحة
> ضوئياً (عربي/فرنسي) إلى عناصر مكتبة حسب المستوى والمادة» + توحيد
> الموديل الموصول عبر opencode على كل عناصر المشروع.

### الموديل الموحّد — قرار معماري (كل الوكلاء على موديل واحد)
- كل الوكلاء الثلاثة عشر (11 السابقة + deep-agent + academic-reference)
  على `opencode/nemotron-3.5-super-vl-free`: الرؤية (ضرورية للمراجعة
  العلمية البصرية والتدقيق العميق وقراءة صفحات الكتب) + نافذة 1M +
  قدرات تحليل وكود — موديل واحد بدل ثنائية تحليلي/تنفيذي سابقة
- `switch-provider.sh` و`provider-fallback.py`: قائمة وكلاء واحدة
  وموديل موحّد لكل مزود (console: nemotron super-vl · openrouter:
  nemotron-3-ultra-550b:free · gemini: gemini-pro · groq: gpt-oss-120b ·
  ollama: qwen3:14b · deepseek: deepseek-chat)
- `scripts/deep_audit.py` يحرس السياسة: أي سطر `model:` يخالف
  `opencode.json` = ملاحظة عالية الخطورة + وكلاء مذكورون بلا ملف
  تعريف = متوسطة

### Deep Agent — التدقيق العميق والتحسين الذاتي (جديد)
- **`.opencode/agent/deep-agent.md`**: مهندس التحسين الذاتي — المبدأ
  الحاكم «تحسين واحد لكل دورة»: اجمع (تدقيق فعلي) → شخّص → رتّب →
  حسّن أصغر تغيير → أعد القياس بالحراس → تراجع فوراً عند الكسر → وثّق.
  نطاقه أربع خزائن: مكوّنات U2 (موشن غرافيك)، بنّاءو U1 (3D)، أصول U7،
  وأداة المصحح العلمي نفسها (قائمة فحص scientific-reviewer تثري بكل
  نمط خطأ متكرر يكتشفه)
- **`scripts/deep_audit.py`**: محرك القياس — 6 فحوص (الحراس الثلاثة،
  جرد U1/U2/Manim/الأيقونات/الفصول، إحصاءات U7 بالمسودات المتقادمة
  وفجوات تغطية المنهاج، مراحل الدروس وفجواتها، وحدة الموديل، بوابة
  Remotion) → تقرير عربي `output/deep-audit/report-*.md` بجدول ملاحظات
  مرتب بالخطورة + وضع `--json` و`--strict` للأتمتة
- **`.opencode/command/deep-improve.md`**: دورة `/deep-improve` — عرض
  الأولويات على المستخدم، تنفيذ واحد، حراس، تقرير ثلاثة أسطر
- **`docs/DEEP-BACKLOG.md`**: سجل التحسينات (معرف D-xxx، حالة، قياس
  قبل/بعد، أرشيف) — يديره الوكيل العميق حصراً

### الوحدة 10 — المرجع الأكاديمي PDF لصفحة فيسبوك EDUAI Learning (جديد)
- **`schemas/reference.schema.json`**: مخطط كامل (ملخص ثنائي اللغة، 3-8
  مصطلحات، 3-10 حقائق بمصادر إلزامية، مرساة منهاج، مراجع https ≥ 2)
- **`.opencode/agent/academic-reference.md`**: محرر لا مؤلف — لا حقيقة
  بلا مصدر من lesson.json، مصطلحات الكتاب حرفياً، بوابة validate ثم فحص
  بصري للـPDF قبل التسليم
- **`engines/reference-export/export.py`** (+ requirements.txt + labels.json
  + README): مولد A4 بهوية charte 2026 — شريط كحلي باللوغو الرسمي
  الأبيض، شارة مستوى برتقالية، لوحات أرقام موثقة المصدر، مراجع مرقمة
  بروابط تنكمش لتناسب العرض، تذييل الصفحة؛ العربية RTL
- **هندسة عربية صحيحة داخل reportlab**: قاعدة «قياس الكلمات ثم bidi
  لكل سطر» + `base_dir="R"` (وإلا انعكست أسطر تبدأ بصيغة لاتينية مثل
  2n=46) + سقوط آلي لأشكال العرض المفقودة من الخطوط الحديثة (Tajawal/
  Cairo لا تحوي U+FE8D/FE93/FEA9/FEAB/FEE5/FEED — يستبدلها المحرك
  بحروفها الأساسية عبر التفكيك القياسي فتختفي مربعات tofu) + النص
  اللاتيني داخل مرجع عربي يبقى LTR + اللوغو يُقاس بالارتفاع (شبه مربع
  921×716 — القياس بالعرض كان يفيض عن الشريط)
- **مثال جاهز مولّد فعلياً**: `examples/fonction-reproductrice-homme/
  reference.json` + `social/reference/fonction-reproductrice-homme_
  reference_ar.pdf` (318KB، مصطلحات وحقائق من lesson.json المرجعي حصراً)
- **`pipelines/10-academic-reference.md`**: الخط السباعي ببواباته
- **validate.py**: نوع جديد `reference` (فحص دلالي: slug الدرس، مصدر كل
  حقيقة، استلزام مراجع review) + reference.json في فحص `--all`

### الوحدة 11 — ماسح الكتب المدرسية (جديد)
- **`engines/textbook-scanner/scan.py`**: ستة أوامر — `render` (PyMuPDF
  ثم pdftoppm ثم يدوي، بالإعدادات DPI/صفحات/لغة) · `chapter` (هيكل
  فصل من فهرس الكتاب بالمستوى والمادة) · `crop` (اقتصاص الأشكال
  بصناديق النسب المئوية) · `annotate` (النوع + وصف fr/ar) · `finalize`
  (بوابة لا وصف ناقص ولا صفحة كاملة بلا قرار، توليد asset.json وbuild.py،
  تثبيت + library.py validate + index آلياً) · `status` (استئناف الجلسات)
- **البنية المعمارية**: منطقة تحضير `output/textbook-scan/<book>/` —
  المكتبة لا تحتضن مانييفستاً ناقصاً أبداً؛ الناتج النهائي
  `library/manuel/<niveau>/<matiere>/<chapitre>/` (حسب المستوى وحسب مادة
  الاختصاص) بنفس مخطط U7 وباني اللوحات plates.py
- **`.opencode/command/scan-textbook.md`** + **`pipelines/11-textbook-scan.md`**
  + README عربي شامل: الوصف يقرؤه الموديل الموحّد VL من صور الصفحات
  نفسها (لا OCR خارجي)، بمصطلحات الكتاب حرفياً، وما لا يُقرأ بثقة
  يُسأل عنه المستخدم
- **إعادة هيكلة بنك v2.8** (482 صورة، 15 فصلاً): من
  `library/manuel/<chapitre>/` إلى `library/manuel/4eme-sciences-
  experimentales/svt/<chapitre>/` — بلا أي تغيير في المحتوى أو
  المعرفات (مسارات $schema مصححة 4 مستويات، INDEX مولّد مجدداً،
  manuel_images.py يفهرس بـ rglob)
- **`library.py`**: فلاتر جديدة `--level` و`--domain` (تحمل حقلي
  level/domain في INDEX المولد)

### التوثيق والحراس
- AGENTS.md v3.9: §3 معمارية 9 محركات/11 وحدة + سياسة الموديل الموحّد ·
  §5 صفوف المرجع الأكاديمي وdeep-improve وscan-textbook · §10 ثلاثة أوامر
  ووكيلان جديدان · §12 خريطة محدثة
- studio.properties.json: codename جديد + وحدات u9/u10/u11/deep_agent +
  upgrades.v3.9.0 · README.md كتلة إصدار جديدة · docs/UNITS.md +U9/U10/U11
- docs/FREE-MODELS.md: جدول الوكلاء↔الموديلات أعيد كتابته بسياسة الواحد
- الحرس: brand_check 110/110 PASS (sparkles محذومة مجدداً بعد عودتها من
  محاكاة الاستعادة) · validate --all: الدرس المرجعي بمرجعه الجديد PASS ·
  library validate 58/58 · deep_audit: 1 ملاحظة منخفضة (node_modules غائب
  في بيئة القالب — بند D-001 في السجل)

## [3.8.0] — 2026-12-11 — « purges anti-AI-slop » : le thème ne ressemble plus à de l'IA

> الطلب: « fais les changements nécessaires dans le thème de brand pour
> enlever l'AI slop des vidéos » — الهدف: فيديو يشبه إنتاجاً تحريرياً بشرياً
> لا رندر ذكاء اصطناعي. العمق يأتي من تسلسل الأسطح والحدود، أبداً من تأثير.

### Tokens — config/eduai.theme.json (v3.5.0 → v3.8.0)
- `colors.glass` (شفاف) → `colors.panel` معتم 100٪: `#1A2E4A` + حد `#2C4A6E` — نهاية الزجاج المصنفر؛ alias قديم في theme.ts يعيد القيمة المسطحة تلقائياً
- `gradients` كله يُستبدل بسياسة «صفر تدرجات»: خلفية Navy 100 إلى تماماً، نص أبيض/كريمي صريح، أشرطة وأزرار بلون واحد — التدرج الوحيد المتبقي هو «AI» في اللوغو الرسمي (PNG)
- `shadow.glowPrimary/glowSecondary` حُذفا؛ `shadow.card = "none"` — الفصل بالحدود لا بالظلال
- `bg.vignette` حُذف — لا تعتيم أطراف
- `motion.noPulse` قاعدة جديدة: عنصر يظهر مرة ويبقى ثابتاً — اللوغو لا يتنفس

### Remotion — النظام التصميمي كله في aplats (31 ملفاً)
- `SceneShell`: حُذف التوهجان القطريان + vignette + هالة نقطة الفصل + تدرج شريط التقدم (أصبح Orange 100 صريحاً)
- `EndCard`: اللوغو ثابت بلا نبض ولا drop-shadow؛ CTA بلون واحد بلا تدرج ولا ظل (مطابق أخيراً لقاعدة ctaPill في design v2)
- `KineticText`: default أصبح `underline` مسطحاً؛ نمط glow يُقبل للتوافق لكنه يؤول للتسطير — وأداء أسرع (لا spring لكل كلمة×إطار)
- `TransitionStack`: انتقال `glow` (وميض هالة) يُحظر — يؤول إلى fondu
- المكوّنات كلها (QuizCard، BarChart، Timeline، CalloutBadge، RockCycle، PedigreeChart، PhylogenyTree، PunnettSquare، SummaryMap، ComparisonSplit، ChapterCard، AnimatedTitle، CounterStat، SmartArrow، LineChart، StratColumn، LowerThird، DiagramLabel…): صفر textShadow / drop-shadow / backdropFilter / linear-gradient / radial-gradient / ظلال 0 0 Xpx
- مشاهد `soi-non-soi` (kit + segments-a + segments-b): حُذفت بوكيه الغبار العائم وهالة الخلية وتنفس النواة وهالات العقد النابضة والخلايا الملوّنة بتدرجات شعاعية — كل الرسم العلمي أصبح مسطحاً بحدود نظيفة

### Blender — التأثيرات الجاهزة معطلة افتراضياً
- `setup_film_look(bloom=0.0)`: لا Fog Glow إلا بطلب صريح (ظاهرة ضوئية حقيقية)
- `add_bokeh_particles(count=0)`: الغبار العائم = أوضح علامة رندر الـAI
- `set_world_haze(density=0.0)`: لا هالة حجمية إلا لظاهرة جوية
- `make_membrane`: سقف فريزنل خُفّض 0.15→1.0 يصبح 0.05→0.40 وedge_glow 0.55→0.30 — ليزر حافة يُقرأ ولا يتوهج
- `brand_intro.py`: حُذف مستوى «Fond_lueur» المتوهج خلف اللوغو؛ الأقمار 6.0→2.5؛ إضاءة اللوغو الذاتية 0.55→0.30؛ لا نبض في العقدة الختامية
- المكتبة: glow الداخلي ≤ 0.2 (الطبقة الجيولوجية كانت 1.4!) وemission ≤ 2.4
- القالبان المرجعيان cell_3d/organ_3d: بلا بوكيه/brume/bloom — العمق من المواد والإضاءة الثلاثية وطبقات الخلايا الشقيقة وعمق الميدان

### أصول وأدوات
- 4 خلفيات SVG أُعيدت مسطحة (bg-lab-grid بدون vignette/توهجات، bg-glow-blobs أصبحت شبكة سداسية مسطحة، bg-summary-radial بلا توهج مركزي، bg-geology-strata بشرائط شفافة صريحة)
- أيقونة `sparkles` حُذفت من الكتالوجين — أيقونة «الذكاء الاصطناعي» الأولى
- Manim: `glass_card` → `panel_card` (fill_opacity 1.0، الاسم القديم alias)
- `scripts/brand_check.py` v3.8: +30 مراقبة جديدة (jetons + فحص src Remotion + أصول + افتراضات Blender) — 110 مراقبة PASS
- `eduai-verify.mjs` R7 يطلب `colors.panel.fill/border` بدل glass/vignette
- brand.md: قسم §5bis «قاعدة مكافحة الـAI slop» + تحديث §5/§6/§7/§9؛ storyboard.design.json: لا هالات، لا عقد مضيئة، عمق من تسلسل الأسطح
- validate.py --all: 0 فشل 0 تحذير · eduai-verify.mjs: 8/8

## [3.7.0] — 2026-12-11 — حزمة الجيولوجيا والأحياء المتقدمة + أداء المعاينة

> الطلب: «عناصر متقدمة لمكتبة الاستوديو في البيولوجيا والجيولوجيا تسرع
> الأداء وترفع الحرفية» — مجال جيولوجي كامل جديد + سد فجوات بيولوجية +
> ثلاث أدوات أداء، كلها داخل عقد المكتبات القائمة بلا كسر توافق.

### مضاف — Blender U1 (+15 بنّاء ← 56)
- **`engines/blender/library/geology.py` (جديد — 10 بنّائين)**: بنية الأرض
  بمقطع ربعي بـ bmesh (قشرة/ستار/لبان + قصابات) وanimate_rotate؛ بركان
  طبقي بثلاث حالات (dormant/active/erupting) بقبة حمة ودخان؛ حدود صفائح
  divergent/convergent/transform مع animate_drift لكل نمط؛ طيات محدب/محدب؛
  تصدعات طبيعي/عكسي بمؤشري نزوح؛ عمود طبقي بسطح عدم توافق؛ شبكات بلورية
  nacl/cubic/graphite بروابط موجهة آلياً؛ أحافير أمونيت/ثلاثي فصوص؛ عينات
  صخرية نارية/رسوبية/تحولية؛ أمواج زلزالية بـ animate_waves/animate_shake.
- **`engines/blender/library/bio_advanced.py` (جديد — 5 بنّائين)**: المتقدرة
  بأعراف وATP متوهج (animate_matrix)؛ الغشاء البلازمي بثنائية فسفورية
  وقناة وكوليسترول ونقلين passive/active (animate_transport)؛ تضاعف ADN
  بثلاث مراحل مع قطع أوكازاكي؛ الاستنساخ بثلاث مراحل؛ نموذج نظام بيئي
  temperate/arid.
- **`eduai_materials.py`**: مفتاح `geology` (#FFB347 — نفس قيمة warning
  عمداً) مطابق domain.geology في theme.json وManim؛ مفتاح THEME ثالث
  مضاف بعد immunity/pathogen (v2.5) — brand_check يبقى أخضر.

### مضاف — Remotion U2 (+6 مكوّنات ← 25، فهرس v2.2.0)
- `GeoTimeline` (سجل جيولوجي بحقب وأعمار Ma — الأقدم يميناً RTL)،
  `RockCycle` (دورة صخور بأسهم دائرية)، `StratColumn` (عمود طبقي يكشف من
  الأسفل + سطح عدم توافق)، `PedigreeChart` (شجرة عائلية بأجيال ومربعات/
  دوائر وحاملين)، `PunnettSquare` (échiquier تهجين بتظليل النتيجة)،
  `PhylogenyTree` (cladogramme بشارات خصائص مشتقة). كلها rtl/domain
  قابلان للضبط — مسجلة في library.json وCOMPONENTS.md.

### مضاف — Manim (+1 قالب ← 5)
- `templates/tectonic_scene.py`: التوسع المحيطي والشذوذ المغناطيسي
  (ظهرة + لوحان + شرائط قطبية متماثلة + سهما تباعد) على EduaiScene.

### مضاف — الأداء (تسريع المعاينة)
- **`engines/blender/render_profiles.json`**: لوحات draft/standard/final
  عبر `render_settings(profile=…)` و`render_still(profile=…)` — draft
  (ربع دقة + 16 عينة) للتحقق البنيوي، final للقطة النهائية.
- **`detail="lite"`**: البنّاؤون الثقيلون (11) ينصّفون أجزاءهم للمعاينة.
- **`library/preview_grid.py`**: لوحة مصغّرات لكل البنّائين دفعة واحدة
  + INDEX.json — اختيار الأصول بالعين بدل بناء تجريبي لكل مرشح.

### محدث
- `AGENTS.md` (v3.7): مصفوفة المحركات +3 صفوف (جيولوجيا 2D/Manim/3D)
  وقاعدة معاينة 3D السريعة في قواعد الحسم.
- `docs/UNITS.md`، `engines/blender/library/LIBRARY.md`،
  `docs/COMPONENTS.md`، `engines/remotion2d/src/library/library.json`:
  فهارس وعدادات مطابقة للواقع (56/25/5).
- `config/studio.properties.json` + `config/video.properties.json`: 3.7.0
  + u1.assetsCount 56 + u2.componentsCount 25 + ملاحظات v37/v22.

## [3.6.0] — 2026-12-11 — Audit technique + économie du contexte (tokens) et outillage déterministe

> Demande : « lance l'amélioration étape par étape » — audit complet (architecture,
> tokens, qualité) puis implémentation priorisée, sans toucher au rendu ni à la charte.

### Corrigé (bugs trouvés par l'audit)
- `engines/scene-generator/generate.py` : échafaudage Manim appelait `self.eduai_title()/eduai_write()`
  qui n'existent pas dans `EduaiScene` (eduai_style.py) → `self.title()` + `Write()` réels.
- `AGENTS.md` §1 : identité visuelle encore « بنفسجي v2.7 » → charte 2026 navy/orange.
- `engines/mastering/master.py` : commande mux avec `"ffmpeg"` littéral (ignorait ffmpeg_util)
  → `FFMPEG` résolu ; manifest devinait résolution/crf par sous-chaîne « 1080 » → lit `profiles.json`.
- `engines/remotion2d/package.json` : `@types/react` déclaré deux fois.
- `pipelines/02-storyboard.md` + `.opencode/agent/storyboard-architect.md` : la structure
  lesson-full (6-8 min) était présentée comme obligatoire alors que brand-standard est le défaut (v3.1).

### Économie de contexte (objectif n°1 : tokens)
- **`scripts/plan_brief.py` + `schemas/brief.schema.json`** : digest déterministe `brief.json`
  (~5KB) — wpm, fenêtres des plans, budgets, constantes de mouvement, palette, index des scènes,
  hash du storyboard (staleness). Remplace la lecture de video.properties.json (19KB) + exemple
  storyboard (30KB) + theme (8KB). Mode `--scene Sxx` : la scène courante seule + voisins.
- **AGENTS.md 24,2KB → 15,3KB (-37%)** : dédoublonnage avec config/, nouvelle section §11
  « économie du contexte » (règles de lecture minimales obligatoires).
- **`config/studio.properties.json` 21,3KB → 8,9KB (-58%)** : log upgrades archivé dans
  `docs/UPGRADE-LOG.md` (croissance infinie supprimée).
- **`pipelines/02-storyboard.md` 7,9KB → 4,3KB (-45%)** : la table des 6 plans renvoie vers la
  config au lieu de la recopier.
- Agents/commandes rewirés vers le brief : storyboard-architect, motion-designer, manim-animator,
  blender-artist, director, new-lesson, build-scene (digest par scène au lieu du storyboard entier).

### Cache et itération par scène (objectif n°2 : ne pas refaire tout)
- **`generate.py --changed-only`** : inputHash SHA-256 par scène (scene excl. reviewStatus) stocké
  dans scene.json ; régénère uniquement les scènes nouvelles/modifiées. La porte d'approbation
  s'applique au périmètre demandé (--only) — modifier une scène ne requiert plus de ré-approuver
  tout le storyboard. Le code créatif déjà rempli (scene.py/.tsx) n'est jamais écrasé sans --force.
- **Cache TTS** (`tts_generate.py`) : textHash (texte+voix+rate+pitch) par scène ; les scènes
  inchangées sont sautées et gardent leurs timings sync — `--force` pour tout refaire.
- **`engines/remotion2d/sync-assets.js`** : copie incrémentale (mtime+size, mtime préservé)
  au lieu de rm+copy de l'arbre entier à chaque pré-hook.

### Déterminisation des étapes non créatives
- **`scripts/concat.py`** : fusion des scènes en CLI reproductible (ordre storyboard, ffmpeg concat,
  ffprobe Δ≤2s, codes de sortie) — l'étape était jusqu'ici un savoir tribal documenté seulement
  dans pipelines/06.

### Vérifié après modifications
`validate.py --all` 5/5 PASS · `brand_check.py --strict` 78/78 PASS · `eduai-verify.mjs` 8/8 ·
`generate.py --dry-run` 13 scènes · concat.py échec propre avec liste des manquants · plan_brief OK.


## [3.5.0] — 2026-12-09 — لغة بصرية للستوري بورد (design v2) من الملصقات المرجعية للقناة

> طلب المستخدم: «utilise ce design storyboard pour améliorer my brand
> storyboard design» مع رفع ملصقتين مرجعيتين لقناة EDUAI Learning:
> ملصق القناة (SVT · البرنامج الرسمي التونسي) وستوري بورد رحلة المستخدم
> في 6 خطوات. القاعدة الذهبية المعتمدة: **بنية الملصقات بألوان اللوحة** —
> تُتبنى البنية والعناصر والشخصيات والمخططات، وتُترجم كل تدرّج خارج
> اللوحة (teal، أخضر، ذهبي، أحمر، سادة) إلى رموز اللوحة 2026.

### أُضيف — نظام تصميم كامل
- `config/storyboard.design.json` (جديد): المصدر الآلي للغة البصرية —
  18 عنصراً بصرياً (motifs) بوصفها ورموزها واستخداماتها لكل لوحة:
  circuit · hexLattice (شبكة سداسية جزيئية ≤ 15٪) · dnaHelix (لولب ADN
  كريمي→برتقالي بعقد مضيئة) · isometricCutaway (قطع جيولوجي بطبقات) ·
  vignetteInset (ميدالية بيئة تونسية/واحة) · microscope · characters
  (معلمة بحجاب برتقالي 100 + تلميذ) · mascot (روبوت أبيض بهوائي برتقالي) ·
  tabletDashboard (لوحة نتائج 16/20) · quizChips (A-D بالتمييز البرتقالي) ·
  scoreCard (كأس برتقالي 60 + نتيجة + توصيات) · chatBubbles · leaderLine
  (خط قائد بعقدة قطر 6px) · flowArrow (أسهم منحنية تُرسم على إيقاع الصوت) ·
  badgePanel (البرنامج الرسمي + علم رسمي ≤ 2٪) · chipRow (≤ 4 حبوات) ·
  ctaPill (زر اشتراك وحيد برتقالي 100 بنص كحلي) · footerBand (شريط ختام
  بخط علوم الحياة والأرض + أيقونات + URL).
- `colorAdaptation`: جدول إلزامي يترجم كل تدرّج من الملصقات إلى رمز
  اللوحة (teal→برتقالي 100 · نجاح أخضر→برتقالي 100 وفق v3.2 ·
  ذهبي→برتقالي 60 · terracotta→برتقالي 80/كحلي 65 · سادة→برتقالي 10 ·
  روبوت teal→أبيض+برتقالي 80) — والعلم التونسي رمز رسمي فقط لا لون واجهة.
- وصفات اللوحات الست `plans6Recipes` + تخطيط الوثائق البشرية
  `documentLayout` (ترقيم «01 —» الطباعي، شبكة 2×3، أسهم في المزاريب،
  شريطا رأس وخاتمة).

### حُسّن — التكامل عبر الاستوديو
- `config/eduai.theme.json` → 3.5.0: كتلة `storyboardDesign` (معرّفات
  العناصر + وصفات اللوحات + القواعد الأربع: مقطع برتقالي واحد قوي، العلم
  رمز ≤ 2٪، الشخصيات في اللوحتين 02 و06، تسطيح بلا ظلال).
- `config/video.properties.json` → 3.5.0: كل لوحة من لوحات brand-standard
  تحمل الآن وصفها البصري الموسع بحسب الوصفة + حقل `designMotifs` آلي.
- `config/brand.md` → v3.5: قسم §6ter كامل (مكتبة العناصر + قواعد
  التصميم v2 السبع) وجدول 6bis بالترقيم «01 —».
- `templates/storyboard.preview.md`: قالب معاينة بأسلوب الملصقة —
  شريط رأس، لوحات مرقمة 01—06 بعناصر التصميم، شريط خاتمة.
- `engines/scene-generator/generate.py` (v3.5): يقرأ نظام التصميم
  (`load_design` بمتوافقية رجعية 100٪ عند غيابه) ويحقن وصفة اللوحة في
  `preview.md` (سطر اللوحة + قسم التصميم) وفي docblock ستوبات Remotion،
  مع تراجع آلي من نوع المشهد إلى رقم اللوحة عند غياب حقل plan.

### أُضيف — المثال المرجعي brand-standard الثاني
- `examples/genetique-humaine/` (الوراثة البشرية — T2-C2، صيغة
  brand-standard): 22 لوحة ≈ 120 ث (نوافذ اللوحات مطابقة تماماً)،
  202 كلمة بأداء تونسي، لقطة Blender وحيدة (لولب ADN بمظهر رندرات
  المجهر)، كل وصف بصري يوثق عناصر design v2 المستعملة —
  `validate.py`: صفر أخطاء صفر تحذيرات.

### أُضيف — المرجع البصري البشري
- `docs/storyboard-design-reference.html` + `docs/fonts/` (Playfair
  Display + Italic، Inter، Cairo): صفحة مرجعية بأسلوب الملصقة تعرض
  الخطط الست برسوم SVG مركبة (جينيريك بالشبكة السداسية، شارة البرنامج
  + الثنائية، ميدالية الواحة + خطوط القائد، القطع الجيولوجي + الأسهم،
  بطاقة النتيجة، CTA + التميمة + الشريط الختامي)، ومكتبة العناصر
  الـ18، وجدول الترجمة اللونية، والقواعد السبع — كله بألوان اللوحة
  حصراً. تصدير PDF مرافق `eduai-storyboard-design-v2.pdf`.

## [3.4.1] — 2026-12-09 — معايرة إيقاع الأداء التونسي + أول درس brand-standard مُتقَن

> كشفه الفيديو الاختباري: `ar-TN-ReemNeural` عند `-4%` كان يقرأ بـ~75-95 wpm
> بينما معايرة التصميم 130 wpm (كانت مضبوطة على الصوت المصري السابق)
> فكانت المقاطع تتجاوز نوافذ مشاهدها. المعايرة `+4%` تصل ~130-135 wpm
> للنص الإعلاني العادي مع بقاء طبيعية الأداء التونسي.

### أُصلح — معايرة الإيقاع
- `engines/voice/voices.json`: `ar-TN.rate` من `-4%` إلى `+4%` مع ملاحظة
  المعايرة — نصوص التعداد (أولاً/وثانياً/النقطتان) تُبطئ القراءة أيضاً
  فتُكتب انسيابية في الستوري بورد.
- نص الفحص المرجعي: 11 كلمة كانت 5.78 ث عند ‎-4% (≈123 wpm) وصارت ≈134 wpm
  عند ‎+4% — مطابقة لمعادلة المشاهد `words/130*60+1.5`.

### أُضيف — الدرس المرجعي المُتقَن الأول بصيغة brand-standard
- `output/soi-non-soi/`: «الذات واللاذات» (T5-C1) — 22 لوحة ≈ 121 ث،
  185 كلمة بأداء تونسي (ar-TN-ReemNeural)، كاريوكي تعريف بـKineticText،
  ترجمة SRT/ASS (36 سطراً)، إتقان standard بموسيقى العلامة
  (مقدمة t=0→3.0 قصّاً محاذياً للجينيريك، خاتمة t=115→121 بتلاشٍ نظيف،
  سرير بـ sidechain ducking، ‎-16.1 LUFS).
- مشاهد Remotion جديدة: `src/scenes/soi-non-soi/` (kit + 22 قطعة) +
  تركيبة `SoiNonSoi` (3630 إطاراً) مسجلة في السجل المركزي — بوابة الجودة
  8/8 وvalidate.py وqa_check PASS.
- S13 «الخلية»: بديل Remotion لمشهد Blender بمظهر رندرات المجهر (نواة
  برتقالية متوهجة تتنفس، غشاء بلوري بحافة مضيئة، متقدرات مصقولة بأعراف،
  كثافة كروماتينية، جزيئات بوكيه عائمة) — كله داخل لوحة الشارة.

## [3.4.0] — 2026-12-09 — أداء تونسي افتراضي + حرفية أشكال 3D بمستوى المراجع

> طلب المستخدم: «الصوت المولد باللغة العربية صوت شرقي بينما التطبيق موجه
> أساساً للتونسيين — حدد نبرة الصوت المولدة على أن تكون باللغة العربية
> أداءً تونسياً إذا لم يحدد المستعمل نبرة أخرى» و«طور الأشكال المستعملة
> لتكون أكثر حرفية — الموشن المولدة تقترب من [المراجع المرفوعة]».

### الصوت — الأداء التونسي الافتراضي
- **المشكلة**: `voices.json` كان يفرض صوتاً مصرياً (`ar-EG-SalmaNeural`)
  للعربية الافتراضية، ويزعم خطأً أن «لا صوت تونسي في edge-tts» — بينما
  edge-tts يوفر أصواتاً تونسية أصيلة (`ar-TN-ReemNeural`/`ar-TN-HediNeural`)
  مجاناً بلا مفتاح.
- **القاعدة الجديدة**: كل تعليق عربي يولَّد بأداء تونسي ما لم يحدد المستعمل
  نبرة أخرى صراحة — النص يبقى فصحى (دقة علمية) بنطق وأداء تونسيين.
- سلسلة القرار موحدة: `video.properties` presets.ar.voiceTag=ar-TN +
  `lang_utils` LANG_TAGS + `voices.json` defaultLanguage + tts.languages
  (ar-TN أولاً) + README/providers — والتجاوز الصريح متاح دائماً
  (`--lang ar-MSA` أو `--voice`)، والدارجة الخالصة تبقى للـ Hook/الإعلان
  (بشري أو ElevenLabs).
- wpm يبقى 130 (نفس معايرة الفصحى) فلا تنزاح ميزانيات الكلمات في
  `validate.py`.

### 3D — «حرفية الأشكال» (مظهر رندرات المجهر الطبية، داخل لوحة العلامة)
- `eduai_materials.py` v3.4 — واجهة جديدة متوافقة رجعياً 100٪:
  - `make_membrane`: غشاء بلوري شبه شفاف بوهج حواف — عقدة فريزنل تقود
    قوة التوهج من زاوية الرؤية (فقاعة زجاجية حية لا كرة ملونة).
  - `make_organelle`: عضية مصقولة منتفخة — subsurface + sheen + coat
    بتوهج داخلي خافت اختياري.
  - `enable_depth_of_field`/`setup_camera(dof_fstop=…)`: عمق ميدان
    سينمائي f/2.2-2.8 بؤرة الموضوع.
  - `add_bokeh_particles`: غبار ضوئي عائم يصبح دوائر bokeh خارج البؤرة.
  - `add_depth_layers`: خلايا شقيقة مموّهة في خلفية/مقدمة المشهد
    (نفس عقد بنّائو المكتبة).
  - `set_world_haze`: هالة حجمية كحلية خافتة (عمق جوي).
  - `setup_film_look`: bloom ناعم (Fog Glow) عبر المركّب — EEVEE وCycles.
  - `finish_organic`: تنعيم موحد (shade smooth + Subsurf).
- القالبان المرجعيان أُعيدا بناؤهما: `cell_3d.py` (غشاء كريمي بلوري +
  نواة برتقالية متوهجة داخل محفظة زجاجية + كثافة كروماتينية + متقدرات
  كبسولية مصقولة + ER دافئة + خلايا شقيقة + بوكيه) و`organ_3d.py`
  (محفظة الغمد بلورية بوهج حواف + أنابيب مصقولة بتوهج داخلي).
- جودة رندر: ظلال ناعمة 1024، raytracing وuse_high_quality_normals عند
  توفرها — كلها بحارس `hasattr` فلا تنكسر على الإصدارات الأقدم.
- الألوان: كل المظهر الجديد داخل اللوحة حصراً (كحلي/برتقالي/كريم) —
  تقنيات المراجع (شفافية، توهج، عمق) دون ألوانها الخارجة عن الشارة.

## [3.3.0] — 2026-12-08 — هوية صوتية للعلامة: كل فيديو يفتح بموسيقى المقدمة ويُغلق بموسيقى الخاتمة

> طلب المستخدم: «أريد أن تحتوي كل الفيديوهات séquence intro وséquence
> sortie مع موسيقى خاصة بالماركة EDUAI Learning — اقترح عليّ موسيقى
> لإدراجها في l'intro وأخرى في sortie». اللوحتان البصريتان موجودتان منذ
> v3.1 (الجينيريك ≤ 3 ث + خاتمة CTA)؛ الجديد هو **التوقيع الصوتي**
> للعلامة في كل فيديو يمرّ بخط الإتقان.

### أُضيف — ملفا موسيقى العلامة (مولَّدان إجرائياً، بلا أي حقوق)
- `assets/music/brand-intro-sting.mp3` (3.00 ث = 90 إطاراً @ 30fps):
  «accroche sonore courte et nette» — همهمة دارة تستيقظ (0→0.55 ث)،
  ثلاث نقرات عقد صاعدة A4→C#5→E5 تحاكي إضاءة عقد المقدمة، هبوط الشعار
  عند 1.55 ث (وتر A add9 + جرس E5 + نقرة A1)، تلاشٍ نظيف عند 3.00 ث.
  الحركة الصوتية ease-out-expo: هجوم سريع واستقرار هادئ — لا ارتداد.
- `assets/music/brand-outro-sting.mp3` (10 ث): نفس عائلة السرير (باد
  A add9 + أجراس B3/E4/G#4)، لفتة حلّ عند 5.8 ث (خامسة A2+E3 + جرس E5
  أخير)، تلاشٍ جيبي 8.5→10 ث إلى الصفر الرقمي.
- الثلاثة (مع السرير) على مفتاح A واحد => مجتمع صوتي متصل: المقدمة تفتح،
  السرير يستمر، الخاتمة تحلّ. بذور ثابتة => توليد حتمي قابل للإعادة.
- نسخ `engines/remotion2d/public/assets/music/` متزامنة.

### أُضيف — المحاذاة الآلية في master.py (v3.3)
- `brand_sting_chain()`: المقدمة تُشغَّل من t=0 وتُقصّ على مدة مشهد
  `type: "intro"` الأول (≤ 3 ث في brand-standard)؛ الخاتمة **نهايتها
  محاذية لنهاية لوحة الختام/الفيديو** (`scene.start + duration - trim`) —
  يعمل مع brand-standard (خاتمة 8-10 ث) وlesson-full (خاتمة 12.5 ث في
  المثال المرجعي) دون أي إعداد.
- ناقل موسيقي واحد من ثلاث طبقات (سرير مقصوص على المدة + مقدمة + خاتمة
  مؤجلة `adelay`) يُخفض كله خلف الصوت بـ sidechain واحد ثم loudnorm ‎-16
  LUFS — بنية ffmpeg تُبنى ديناميكياً حسب الملفات الموجودة.
- «fondu propre et arrêt net» مضمون رياضياً: تلاشي الخاتمة (1.6 ث) ينتهي
  قبل نهاية الفيديو بـ 60ms صمت رقمي، **وناقل الموسيقى كله** يتلاشى في
  آخر 2 ث ويصمت 100ms قبل النهاية — إغلاق نظيف دائماً حتى لو حُذفت
  الملفات أو غاب مشهد الختام.
- غياب أي ملف يُخطَّى بتخطٍّ رشيق (لا فشل أبداً)؛ بيان الإتقان يوثّق
  `brandMusic` (مسارا المقدمة/الخاتمة).

### أُضيف — المقابض في profiles.json (لا أرقام صلبة في الكود)
- `music.intro` / `music.outro` في `standard` و`burned-ar`:
  `path` + `gainDb` (المقدمة ‎-6 — لحظة توقيعية مسموعة فوق السرير،
  الخاتمة ‎-8 — تخفض خلف صوت CTA بالدكنغ ثم تُغلق بعد انتهائه).
- `clean` تبقى صوتاً فقط بقرارها (للعرض الصفي).

### التوثيق
- `assets/music/README.md` أعيدت هيكلته: جدول الملفات الثلاثة، شرح الناقل
  والمحاذاة، أوامر ffmpeg جاهزة لقصّ بدائل الإنترنت بالمواصفات، و**جدول
  اقتراحات ملموسة** لبدائل حرة (Pixabay بلا نسب: Minimal Tech Logo Snap،
  Ambient Outro Music – Calm Cinematic Ending... + Incompetech CC-BY:
  Loping Sting، Dreams Become Real) مع كلمات البحث لكل دور.
- `engines/mastering/README.md`: فقرة المتطلبات تحدّثت للملفات الثلاثة.
- studio.properties: `version` 3.3.0 + مدخل upgrades/v3.3.0 + تحديث سطر
  المراحل الآلية.

### الاختبار الآلي
- `eduai_test_brand_music.py` (خارج الشحنة): **17 فحصاً كلها PASS** —
  محاذاة الصيغتين (قصّ 2.8 ث للمقدمة، خاتمة 110.8→120.0 في
  brand-standard و377.0→387.0 في lesson-full)، تخطّي الملفات الغائبة،
  إثبات A/B: المقدمة أعلى بـ **+18.6 dB** والخاتمة بـ **+13.6 dB** من
  النسخة بلا موسيقى العلامة، المدة 120.00 ث بالضبط، التلاشي النهائي
  ‎-53.9 dB، آخر 60ms صمت رقمي تام، ولا شيء بعد النهاية.

## [3.2.0] — 2026-12-08 — تطهير كامل: لا لون واحد خارج لوحة الشارة (ولا الأخضر ولا الأزرق)

> طلب المستخدم: «ثيم العلامة الحالي يحتوي على ألوان من الثيم الأول كاللون
> الأزرق واللون الأخضر، وهذه الألوان غير موجودة بالألوان العلامة التي
> مكّنتك منها». التشخيص: ترميز `state`/`domain` وخامات Blender ومخططات
> المكتبة كانت ما تزال تحمل بقايا الثيم الأول (v2.5/v2.6) رغم تحويل
> v3.0 الأساسي — لأن الدومينات صُنّفت يومها «ترميز علمي خارج لغة العلامة».
> v3.2 تُلغي هذا الاستثناء: **كل** لون في الاستوديو يصبح من لوحة charte
> graphique 2026 حصراً (كحلي + gamme برتقالي + كريم + محايدات).

### أُصلح — الألوان الدخيلة في الثيم والخامات (state/domain/materials)
- `config/eduai.theme.json`: `state.success` أخضر `#3DDC97` → **برتقالي 100**
  `#FF6B2B` · `state.warning` كهرماني `#FFB703` → **برتقالي 60** `#FFB347`
  · `state.danger` مرجاني `#FF5C7A` → **برتقالي 80** `#FF8C42` ·
  `state.info` أزرق `#53D8FB` → **برتقالي 30** `#FFCF8D` · الدومينات:
  biology برتقالي 100، geology برتقالي 60، hormone برتقالي 30، genetics
  برتقالي 80، anatomy `#C4B5A5` · `brand.primaryDeep` بني محروق `#CC4D12`
  → برتقالي 80 (لا «برتقالي محروق» خارج الشارة).
- `engines/blender/eduai_materials.py`: كل مفاتيح الترميز (warning/danger/
  biology/hormone/genetics/anatomy/immunity/pathogen/neuro/muscle/
  primaryDeep) داخل اللوحة — خلايا الذات `#C4B5A5`، الممرض برتقالي 100
  (الإشارة)، المحور العصبي أبيض، العضلي برتقالي 10.
- `engines/manim/eduai_style.py`: نفس الجدول — التعليق «ترميز علمي خارج
  لغة العلامة» يصبح «داخل لغة العلامة».
- الظل والتعتيم: `rgba(4,10,18,*)` شبه الأسود → `rgba(13,27,42,*)` من
  كحلي 100 نفسه (theme.json وbg-lab-grid)؛ حشوة لوحة الجودة في qa_check
  `#0B1626` → `#0D1B2A`.

### أُصلح — 13 مخطط SVG في المكتبة + الخلفيات (318 استبدالاً)
- كل مخططات `library/svt/` أعيد تلوينها بجدول الأدوار: الأخضر → برتقالي
  80، الكهرماني → برتقالي 60، الوردي → برتقالي 30، المرجاني → برتقالي 100
  (الإشارة: الممرض، الاضطراب، الذروة، المصاب)، السلموني → كريم `#FFF8F0`
  (أجسام الأعضاء)، الأزرق الثلجي → `#C4B5A5` (خلايا الذات)، العصبي
  `#8FA8FF` → أبيض، العضلي `#FF7B5C` → برتقالي 10 — حالة خاصة:
  نوى الخلايا في systeme-immunitaire.svg كحلي 100 (نواة داكنة داخل جسم
  دافئ).
- الخلفيات: طبقات bg-geology-strata كهرماني → برتقالي 60 · هالة
  bg-glow-blobs الثالثة بني `#CC4D12` → برتقالي 60 · تعتيم bg-lab-grid
  `#040A12` → كحلي 100 — والنسخ المتزامنة في
  `engines/remotion2d/public/assets/` محدثة معها.
- `scripts/eduai_v26_diagrams.py`: الثوابت نفسها — أي إعادة توليد للمخططات
  العشرة تبقى داخل اللوحة.

### أُضيف — حارس أوسع في brand_check.py
- قائمة المحظورات من 11 لوناً بنفسجياً إلى **25**: تضاف بقايا الثيم الأول
  كلها (`#3DDC97`، `#FFB703`، `#FF6EC7`، `#22D3EE`، `#53D8FB`،
  `#FF5C7A`، `#FF9E6B`، `#6BC7FF`، `#8FA8FF`، `#FF7B5C`، `#CC4D12`،
  `#0B1626`، `#040A12`، `#00D1FF`) — تُرفض في أي ملف خارج التوثيق
  التاريخي (CHANGELOG/MIGRATION/README/studio.properties/brand.md/
  migrate_charte_v3.py).
- `EXPECT` +3 مفاتيح (`state.success`/`state.info`/`domain.geology`) وقيمة
  `primaryDeep` المحدثة — المجموع 17 مفتاحاً متزامناً بين الثيم وManim
  وBlender.
- التعليق «الvert #3DDC97 reste légal (biologie/succès)» — **أُلغي**: لم
  يبق أي أخضر قانوني.

### التوثيق
- `config/brand.md`: §2 جدول جديد «Codage scientifique et états — v3.2
  (tout dans la charte)» بكل الأدوار وقيمها الجديدة وما استُبدل منها،
  وإضافة Gris/Blanc للجدول الأساسي؛ §8 القاعدة 7 توسّع الحظر لكل ألوان
  الثيم الأول.
- studio.properties: `version` 3.2.0 + مدخل upgrades/v3.2.0.

## [3.1.0] — 2026-12-08 — ثيم العلامة يتحول إلى «storyboard type»: 6 لوحات ≈ 2:00 بمنحنى expo حقيقي

> طلب المستخدم: «عدّل ثيم العلامة نحو هذا الستوري بورد» — مواصفة كاملة
> (معالم عامة 1080p + لوحة بلوحة + قائمة تحقق قبل التصدير). الألوان
> والخطوط كانت مطبقة منذ v3.0؛ الجديد هو **تقنين البنية والحركة**.

### أُضيف — صيغتا إنتاج رسميتان (`storyboardFormats` في video.properties.json)
- **`brand-standard` (الافتراضية لكل درس جديد)**: «storyboard type charte
  2026» — 6 لوحات ≈ 2:00: جينيريك ≤ 3 ث (≤ 90 إطاراً، Blender
  `brand_intro.py`) → hook 3-20 ث (سؤال/رقم مفتاحي بإطار كحلي 85 وخط
  برتقالي 100) → فصل سياق ومفردات 20-50 ث (مسح فصل 12 إطاراً برتقالي
  60 + lower third كحلي 85 بحد 3px) → فصل آلية 50-90 ث (قطع كل 3-5 ث
  بإيقاع الصوت) → تركيب 90-110 ث (2-3 نقاط ببادج برتقالي 100 بنص كحلي
  100) → خاتمة CTA 110-120 ث (زر برتقالي 100 بنص كحلي 100).
  ميزانية كلمات: عربية 150-225 / لاتينية 175-260 · مشاهد 2.5-6 ث · بلا quiz.
- **`lesson-full` (بطلب صريح)**: الدرس الكامل 6-8 د بالهيكل التاريخي
  (Hook 8-12 ث + أهداف + فصول + quiz + خريطة + خاتمة) — توافق كامل مع
  الدروس القديمة (غياب `format` في storyboard.json = lesson-full).

### أُصلح — حرج: منحنى الحركة لم يكن ease-out-expo
- القيمة `cubic-bezier(0.22, 1, 0.36, 1)` كانت **easeOutQuint** بتسمية
  خاطئة. صُححت إلى ease-out-expo الحقيقي **`cubic-bezier(0.19, 1, 0.22, 1)`**
  في eduai.theme.json وvideo.properties.json وbrand.md — «انطلاقة أسرع،
  هبوط أهدأ» كما تنص الشارة.

### أُضيف — قواعد الحركة الست قابلة للقراءة الآلية
- `motion` في الثيم وvideo.properties (متطابقتان، يحرسهما brand_check.py):
  ease-out-expo بلا ارتداد · stagger 6 إطارات · **zoomMax 1.10** ·
  **cutCadenceSeconds 3-5** · **genericMaxFrames 90** · نص على البرتقالي
  دائماً كحلي 100 (`text.onBrand`).
- Manim: `EASE_OUT_EXPO` + ثوابت `STAGGER_FRAMES/ZOOM_MAX/CUT_CADENCE/
  GENERIC_MAX_FRAMES` في eduai_style.py، و**`EduaiScene.play` يفرض
  ease-out-expo افتراضياً** في كل حركة (يتجاوز فقط بتمرير rate_func= صراحة).
- Remotion: تصدير `MOTION` و`clampZoom` في theme.ts — المشاهد تستورد
  القواعد بدل أرقام صلبة (تدقيق المكونات: KineticText 1.06، EndCard
  1.05 — كلها ≤ 110٪).
- Blender: `brand_intro.py` 90 إطاراً مطابق للحد (يحرسه brand_check).

### أُضيف — تحقق الصيقتين (validate.py + brand_check.py)
- `storyboard.schema.json`: حقل `format` أعلى الملف + حقل `plan` (1-6)
  لكل مشهد + نوع `hook` في enum الأنواع.
- validate.py يقرأ الصيغة ويطبق: نوافذ اللوحات (±1 ث)، **جينيريك ≤ 3 ث
  (فشل)**، **hook إلزامية (فشل)**، أرقام لوحات تتصاعد (فشل)، تجاوز
  النافذة (تحذير)، ميزانيات الكلمات والمدد لكل صيغة، quiz في
  brand-standard (تحذير). الدروس القديمة تمر كما هي (اختبار آلي: PASS
  للصيغة السليمة، 3 أعطال مستهدفة للصيغة الكاسرة).
- brand_check.py: +18 فحصاً (69 إجمالاً) — تطابق الثيم/الخصائص/Manim/
  Blender على منحنى الحركة، وحضور brand-standard بست لوحات كاملة.

### التوثيق
- `pipelines/02-storyboard.md`: هيكل مُعاد صياغته بالصيقتين + قائمة
  التحقق قبل التصدير (لغة/اتجاه/بنفسجي/برتقالي-على-فاتح/جينيريك/expo).
- `config/brand.md`: §6 تصحح المنحنى وتضيف مرجع الآلة، §6bis جديدة
  للوحات الست.
- `AGENTS.md`: قسم التوقيت يعرض الصيقتين والخطوط المصححة
  (Playfair/Inter أولاً باحتياط Cairo/Tajawal).

## [3.0.1] — 2026-12-07 — الشعار الرسمي PNG في كل مكان: نهاية الشعارات المعاد بناؤها برمجياً

> طلب المستخدم: «أزل الشعارات المولّدة افتراضياً من الفيديوهات وحسّن اسم
> العلامة والشعار — أو استعمل الـPNG». التحليل البصري أكد أن إعادة البناء
> المتجهية تفقد تفاصيل القبعة-الدائرة وتقلل التباين وتبدو «مولّدة آلياً»،
> فحُسم الخيار: **الملفات الرسمية للقناة كما رفعها المستخدم، دون أي رسم
> برمجي**.

### أُصلح — حرج: الشعار المعاد بناؤه في الفيديوهات المولّدة
- `assets/brand/` كله أصبح PNG رسمية: `logo-full.png` من
  `eduai_logo_t.png` (كحلي+برتقالي، 1245×854)، `logo-white.png` من
  `eduai_logo_white_transparent2.png` (921×716)، `logo-mark.png` من
  `eduai_icon_transparent.png` (851×933)، `logo-watermark.png` مشتقة من
  النسخة البيضاء (ارتفاع 160px)، و`logo-black.png` = النسخة الرسمية
  كما هي (لا تلوين أحادي بعد اليوم).
- حُذف نهائياً: `logo.svg`، `logo-mark.svg` (إعادة البناء الهندسية)
  والمولّد `scripts/eduai_brand_logos.py` — و`brand_check.py` يرفض عودتها.
- `EndCard.tsx`: كان يعرض `logo.svg` المُعاد بناؤه → الآن الشعار الأبيض
  الرسمي `logo-white.png` (ارتفاع 320px) بنبض التوهج نفسه.
- `SceneShell.tsx`: علامة مائية رسمية `logo-watermark.png` في كل مشهد
  (أعلى الجهة المقابلة لشارة الفصل، 60٪ شفافية، ≤5.5٪ من الارتفاع —
  قاعدة charte 2026) مع خيار `showLogo` لإخفائها حيث يظهر الشعار كبيراً.
- `EduaiDemo`/`EduaiStories`: الخاتمة والترويسة تعرضان الشعار الأبيض
  الرسمي وتعطّلان العلامة المائية الصغيرة (لا ازدواج).

### أُصلح — مقدمة 3D (`brand_intro.py`)
- الشعار المعروض: `logo-white.png` الرسمي على الخلفية الكحلية (كان
  `logo-full.png` بنسخته المُعاد بناؤها) بنسبة أبعاده الحقيقية المقروءة
  من PNG.
- حُذفت القبعة المكعّبة ثلاثية الأبعاد (cubes + cylindres): الشعار
  الرسمي يحمل قبعته الخاصة، والقبعة البدائية بدت رخيصة بجانب الملف
  الاحترافي — بقاء المسار المداري وعقده البرتقالية.
- رسالة الخطأ تحيل على الأمر الصحيح: `key <logo.png> --slot white`.

### أُصلح — المصغرات (`thumbnails.py`)
- **انطباق الشارة فوق الشعار**: معادلة الجهة كانت معكوسة — الشارة الآن في
  الجهة المقابلة للشعار (شعار يمين/شارة يسار في العربية، والعكس بالفرنسية).
- زخرفة الدائرة انتقلت للجهة المقابلة كي لا تمر فوق الشعار أبداً،
  وأُنزلت عن مستوى الشارة (0.20h بدل 0.16h).
- نسبة أبعاد الشعار تُقرأ من ترويسة PNG نفسه (`png_size`) بدل نسبة
  صلبة — أي شعار رسمي جديد يعمل تلقائياً.

### أُضيف — `eduai_brand_assets.py` بعقيدة «لا رسم»
- `key <source.png> --slot full|white|mark`: كل ملف علامة يُشتق من رفع
  رسمي للمستخدم (تنظيف + إزالة الحواف + تحييد RGB تحت الشفافية + قصّ
  على المحتوى).
- `variants`: `logo-black.png` نسخة من الرسمي و`logo-watermark.png`
  تصغير للنسخة البيضاء — **لا تلوين أحادي يُعاد رسمه**.

### أُصلح — الضبط والوثائق
- `eduai.theme.json` → 3.0.1: قسم `logo` بملفات PNG فقط ومسار
  الاستبدال الرسمي؛ `brand.md` §9 و`assets/brand/README.md` و
  `docs/COMPONENTS.md` و`README.md` محدثة بالجدول الجديد.
- `brand_check.py`: +3 فحوص (غياب `logo.svg`/`logo-mark.svg`/المولّد)،
  قائمة الملفات PNG فقط، و`MIGRATION.md` ضمن المستتحق التاريخي.
- `studio.properties.json` → 3.0.1 + مدخل upgrades موثق.

## [2.9.0] — 2026-12-04 — تحصين محرك الموشن (Unit 2): إصلاح عطل الترجمة + بوابة جودة + معرض مكوّنات

> مبني على تحليل خارجي لمكتبة الموشن غرافيك كشف عطلاً حقيقياً يمنع الترجمة
> كلياً. الإصلاح فتح الباب لاكتشاف خطأين إضافيين كانا مخفيين خلفه، ثم أُضيفت
> أدوات تمنع عودة هذا الصنف من الأعطال — فالمكتبة لم تُصلح فقط بل نمت: مكوّن
> جديد + معرض + بوابة جودة من 8 قواعد + خطوط محلية بلا إنترنت.

### أُصلح — حرج: عطل مسارات الضبط يمنع الترجمة كلياً
- `src/theme.ts` كان يستورد `../../config/*.json` فيشير إلى `engines/config/`
  غير الموجود — `npm run typecheck` يفشل بخطأين TS2307 ولا يمكن بناء أي مشهد
  ثنائي الأبعاد. الصحيح `../../../config/` (جذر الاستوديو). أُصلح كذلك مدخل
  `include` في `tsconfig.json`.
- **خطأان كامنان كشفهما الإصلاح** (كان استيراد الثيم الفاشل يجعل كل الأنواع
  `any` فيخفيهما): `ComparisonSplit` يستعمل `COLORS.shadow.card` غير الموجود —
  كان سينهار وقت التشغيل (الصحيح `SHADOW.card`)، وسكربت المعرض أُصلح قبل
  الاعتماد (خاصية delay غير موجودة في KineticText).

### أُضيف — بوابة الجودة `scripts/eduai-verify.mjs` (npm run verify)
- 8 قواعد آلية بلا اعتماديات (Node خالص): R1 مسارات الضبط (اختبار انحدار
  للعطل أعلاه) · R2 الألوان (لا hex خام ولا rgba يطابق لون ثيم — `alpha()`
  الجديدة البديل الشرعي) · R3 التوثيق TSDoc · R4 تكافؤ `library.json` مع
  القرص في الاتجاهين · R5 حد 12 كلمة · R6 سجل المشاهد · R7 عقد مفاتيح
  `config/*.json` · R8 الخطوط والأيقونات (كل اسم أيقونة له ملف svg).
- مُختبر باختبار تحوّل: حقن مخالفات (لون خام، أيقونة وهمية) → تُكشف فوراً
  بموضع الملف والسطر ثم تعود خضراء بعد الإزالة.
- `npm run verify` = الفحوص الثمانية + typecheck في أمر واحد — مضافة كبوابة
  رسمية في AGENTS.md قبل أي بناء أو تصدير.

### أُضيف — معرض المكوّنات `EduaiStories` (بديل Storybook خفيف)
- تركيبة جديدة مسجلة تعرض **المكوّنات الـ19 كلها**، كل مكوّن في قطاع مستقل
  ببطاقة تعريف (المعرّف + الفئة) وبيانات نموذجية من منهاج SVT — تُعاين داخل
  بيئة Remotion نفسها بخطوطها وألوانها الحقيقية (`npm run dev` ثم EduaiStories،
  أو `npm run render:stories`).
- يعالج فجوة «لا معاينات منفردة» و«لا مثال تفاعلي» معاً، ويقدم لـ KineticText
  بيانات توقيت نموذجية مدمجة (يظل مصدر الدرس الحقيقي voice/sync.json).

### أُضيف — مكوّن Timeline (19 مكوّناً بدل 18)
- محور زمني أفقي رأسه يميناً (RTL) بمحطات تتنبض وتتناوب بطاقاتها فوق/تحت
  المحور، شارة قيمة زمنية لكل محطة، ولون نطاق خاص لكل محطة — لتكوّن النطائف
  (0→64 يوماً)، الدورة الشهرية، مراحل الاستجابة المناعية. `dir="ltr"` متاح
  للفرنسية/الإنجليزية، مع هوامش أمان تمنع ملامسة البطاقات للحواف.
- مُثبت بصرياً بإطار حقيقي مُخرج ومفحوص رؤيةً (5 محطات، سهم، لا تداخل).

### حُسّن — الأداء والاعتمادية
- **خطوط محلية بلا إنترنت**: `src/fonts.ts` يعيد تعريف التحميل من
  `assets/fonts/` عبر `staticFile` + `delayRender` بدل `@remotion/google-fonts`
  (حُذفت الاعتمادية): تصدير أسرع، نتيجة حتمية، عمل دون اتصال. أي فشل تحميل
  لا يعلّق الفيديو (تحذير ثم متابعة بخط النظام).
- `remotion.config.ts`: جودة JPEG وسطية 90 (تدرجات بنفسجية بلا تحزيز)،
  `crf=18` افتراضياً، وتوازي التصدير قابل للضبط عبر `EDUAI_CONCURRENCY`
  (الافتراضي نصف الأنوية بحد أقصى 8).
- `KineticText`: حساب `spring` للكلمة النشطة فقط عند الحاجة، وإزالة CSS
  transition غير الحتمي (قاعدة حتمية Remotion).
- `SceneShell` و`Icon`: آخر الألوان الخام استُبدلت بالثيم (`alpha()` /
  `COLORS.text.primary` / `COLORS.bg.vignette`) — المكتبة الآن صفرية
  الألوان اليدوية والبوابة R2 تحرس ذلك.
- سكربتات تصدير جاهزة (`render:demo` / `render:stories` / `still:demo`)
  تزامن الأصول صراحةً (اكتُشف أن pre-hooks لا تشتغل للأسماء المركبة مثل
  still:demo).

### أُضيف — توثيق وحوكمة
- `engines/remotion2d/README.md` جديد: البدء السريع، جدول الأوامر، القواعد
  الثماني، ضبط الأداء، وقواعد المساهمة الخمس.
- `scripts/gen-components-doc.mjs` (`npm run docs`): يولّد «الفهرس الآلي»
  في `docs/COMPONENTS.md` من library.json وسجل المشاهد — لا تحديث يدوي.
- `docs/COMPONENTS.md`: قسم Timeline + تحديث المعاينة السريعة + الفهرس الآلي.
- `library.json` 2.0.0 → 2.1.0 (Timeline + إشارة بوابة الجودة)،
  `config/studio.properties.json` → 2.9.0، وبوابة AGENTS.md الرسمية.

## [2.8.0] — 2026-12-04 — بنك صور الكتاب المدرسي (U9): 482 صورة جاهزة للاستعمال

> الصور المستخرجة من كتاب SVT الرابعة علوم تجريبية (CNP تونس 2010) عبر
> iLovePDF — الملف المرفوع `ilovepdf_images-extracted.zip` (487 ملفاً) —
> محوّلة إلى **مكتبة عناصر مرجعية** كاملة تُغذّي إنتاج الفيديو مباشرة:
> كل صورة موثّقة الصفحة، مصنّفة النوع، موصوفة بالفرنسية والعربية، وقابلة
> للتحويل بلوحة واحدة إلى « لوحة وثيقة » 3D بهوية القناة.

### أُضيف — خط أنابيب الربط بالصفحات (خارج الاستوديو، قابل لإعادة التشغيل)
- مطابقة إدراكية (aHash 16×16) بين صور iLovePDF وصور PDF الأصلية:
  415/487 مباشرة، ثم استكمال بالارتباط المتقاطع المُطبَّع (FFT) على
  الصفحات المعروضة للـ72 الباقية — **487/487 موثقة الصفحة**، والصور
  المتكررة على عدة صفحات تحمل قائمة `pages` كاملة.
- 4 صور زخرفية صرفة سقطت بالتصنيف، وdoublon واحد مُدمج ← **482 عنصراً نهائياً**.

### أُضيف — U9 مكتبة صور الكتاب (`library/manuel/`)
- **15 أصلاً جديداً** بنوع `reference-image` (واحد لكل فصل من فصول
  المنهاج الخمسة عشر، المعرّفات `manuel-tXcY-images`) — كل أصل يحمل
  manifest U7 كاملاً + `images.json` يسجل لكل صورة: المعرّف
  (`pNNN-NNNN-type`)، الصفحة، النوع، الوصف **fr + ar**، والأبعاد.
- **التوزيع**: t1=105 · t2=69 · t3=19 · t4=141 · t5=148 صورة —
  الأنواع: مخطط=257، صورة=99، صورة مجهرية=72، منحنى=45، جدول=5، جسم=4.
- صور صفحات افتتاح المحاور (p.5/81/161/264) مرفقة بأول فصل من المحور.
- `IMAGES.json` فهرس رئيسي + `library/manuel/README.md` (المصدر، البنية،
  الاستعمال، قاعدة الاقتباس الإلزامية « CNP تونس 2010 »).

### أُضيف — بنّاء لوحات الوثائق (`engines/blender/library/plates.py`)
- `build_reference_plate(image, caption, page, …)`: إطار معدني بنفسجي
  عميق (#7A1AD6) بلiseré فضي، **الصورة مادة مضيئة** (TEX_IMAGE→EMISSION)
  فتبقى مقروءة في Cycles CPU بأي إضاءة، شارة « p.NN » بنفسجي EDUAI،
  شريط تعليق بخط Tajawal المضمّن + سطر المصدر + علامة القناة، وهالة
  خلفية — و`--animate` يعطي ظهوراً على 48 إطاراً (auto handles فقط،
  بلا أي لمس لمقابض BEZIER).
- `build.py` في كل فصل: `--list` / `--image <id|n>` / `--animate` /
  `--preview --engine cycles` — مُختبر بمحاكاة bpy صارمة (قوائم، اختيار،
  صورة غير موجودة، مفاتيح الحركة).

### أُضيف — CLI البنك (`scripts/manuel_images.py`)
- `list` بمرشّحات `--theme --chapter --type --page --q` (البحث يفحص
  الوصفين الفرنسي والعربي) · `info` · `stats` · `plate <id> --to …`
  (يولّد مجلد لوحة مستقلاً جاهزاً للرندر في أي درس).

### تغيّر — نظام المكتبة
- `scripts/library.py`: النوع الجديد `reference-image` مقبول في
  `TYPES`، والتحقق يشمل البنّاء + `images.json` (وجود كل ملف صورة،
  اكتمال fr/ar، اتساق العدّاد) — **58/58 manifestes validés**،
  `INDEX.json` مُجدّد (reference-image=15).
- صور صفحات المنهاج مربوطة بفصول U8 عبر `origin.lesson` — تصدير الدرس
  يستطيع الاستشهاد بالصور الأصلية بجانب مخططات Remotion.

### منهجية الوصف والترجمة
- التصنيف والوصف الفرنسي: نموذج رؤية على 25 لوحة تماس (كل صورة برقمها)
  — «drop» حصراً للزخارف الصرفة (أسهم/أقواس/رموز معزولة).
- الترجمة العربية: دفعتان مع **معجم علمي ملزم** (النطيفة، الجريب
  المبيضي، الانقسام الاختزالي، الانتشار القفزي، مستقبلات الضغط…) مع
  تدقيق يدوي للمصطلحات المكسورة و11 تصحيحاً لغوياً موثقاً.

## [2.7.0] — 2026-12-02 — الهوية البصرية الرسمية: بنفسجي EDUAI من الشعار الحقيقي

> إعادة بناء الهوية البصرية كاملة انطلاقاً من شعار القناة الحقيقي
> (الصور المرفوعة): **بنفسجي متدرج + فضي + أسود** بدل «كحلي المختبر»
> السماوي. لوحة الألوان مُستخرجة بفحص بكسلي للشعار: `#A63CF2` بنفسجي
> EDUAI، تدرج `#7A1AD6→#CE6FF2`، فضي `#E8E8F2`، خلفية `#130226`.

### أُضيف — كيت العلامة (`assets/brand/`)
- **`logo-full.png`**: الشعار الرسمي المرفوع بعد تنظيفه — إزالة الحافة
  الخضراء (28,041 بكسلاً مصححاً، 0.00% أخضر متبقٍ) + تحييد RGB تحت
  الشفافية قبل إعادة العينة (يمنع نزيف الأخضر في LANCZOS) + قصّ وهامش،
  1600×568.
- **`logo-white.png` / `logo-black.png` / `logo-watermark.png`**: نسخ
  أحادية (بيضاء للفواتح الداكنة، بنفسجية-سوداء للفواتح الفاتحة) مع
  حفاظ على الإغاثة، ونسخة الفيلجرام 451×160 لإزاحة الفيديو.
- **`logo.svg` / `logo-mark.svg` / `logo-mark.png`**: إعادة بناء متجهية
  كاملة بالأسلوب الرسمي — حروف EDU فضية + AI بنفسجية (حروف هندسية
  بمعادلات، صفر اعتماد على خطوط) + قبعة التخرج فوق AI + قوس مداري
  بقمر نقطي + LEARNING بشرطتين جانبيتين. المولّد `scripts/eduai_brand_logos.py`
  قابل للتعديل بارامترياً، والنتيجة فُحصت بفاحص بصري آلي (VLM) على
  مرحلتين — تم إصلاح E المتشقق وU الشبيهة بO ونقطة الـgland الملاصقة
  ثم اجتازت الفحص.
- **`scripts/eduai_brand_assets.py`**: خط أنابيب قابل لإعادة الاستخدام
  على ويندوز — `key <source.png>` (فصل خلفية chroma + anti-fringe) و
  `variants` (أبيض/أسود/فيلجرام).
- **`scripts/brand_check.py`**: فاحص اتساق الهوية (50 فحصاً): الثيم JSON ↔
  Manim ↔ Blender ↔ ملفات الكيت ↔ لا أثر للهوية القديمة — `--strict`
  للبوابات الآلية.
- **`assets/brand/README.md`**: دليل الكيت (الأدوار + اللوحة + إعادة
  التوليد + الترخيص الداخلي).
- **`assets/fonts/`**: خطا العلامة Cairo (خط متغير يغطي كل الأوزان) وTajawal
  (3 أوزان) مضمّنان فعلياً الآن مع ترخيص OFL — كان المجلد وثيقة فقط؛
  يغذي Manim وrsvg والمصغرات دون اتصال.

### تغيّر — الثيم الموحد (`config/eduai.theme.json` v2.0.0)
- الخلفيات: `#130226 / #1D0740 / #2A0C57` أرجواني عميق (كانت كحلية)،
  شبكة وشدة vignette أرجوانية.
- العلامة: `primary #A63CF2` + `primaryDeep #7A1AD6` (جديد) +
  `secondary #CE6FF2` (نهاية التدرج — كانت خضراء) + `tertiary #E8E8F2`
  فضي EDU (جديد).
- نطاقات المفاهيم: `hormone → #FF6EC7` وردي (البنفسجي أصبح لون العلامة
  فلا يجوز لبس المفاتيح) و`genetics → #22D3EE` سماوي، والباقي كما هو.
- التدرجات والظلال والنصوص كلها أرجوانية + قسم `logo` آلي جديد (ملفات
  الكيت وأوامر إعادة التوليد).
- `config/brand.md` أعيدت كتابته بالفرنسية بقواعد الهوية الجديدة، وفيها
  قاعدة صريحة: **السماوي `#00D1FF` محظور في أي إنتاج جديد**.

### تغيّر — المحركات
- **Manim** (`eduai_style.py`) و**Blender** (`eduai_materials.py`): الثيم
  الجديد + مفتاحان `primaryDeep`/`silver` + مادة `make_metal()` الفضية
  الجديدة (لمعان حروف العلامة) — كل بنّاءي المكتبة يرثون الألوان تلقائياً.
- **Blender**: قالب جديد `templates/brand_intro.py` — مقدمة العلامة 3D
  (حلقة مدارية معدنية تدور + 3 أقمار مضيئة + قبعة تهبط وتطفو + الشعار
  الرسمي على مستوى شفاف بتوهج خفيف + دولي كاميرا)، 150 إطاراً @30fps،
  متوافق Cycles CPU، **بلا لمس مقابض BEZIER** (العطب المعروف) — فُحص
  بمحاكاة bpy صارمة كاملة التنفيذ (استيراد + مشهد + 26 إطاراً مفتاحياً +
  مساري الرندر).
- **Remotion**: `SceneShell` توهجات أرجوانية، `Icon` لون افتراضي جديد،
  وكل المكونات الأخرى ترث الثيم تلقائياً من `theme.ts`.
- **الترجمة** (`subtitles.py`): نمط ASS الجديد — ثانوي بنفسجي `&HF23CA6`
  وحدّ أرجواني داكن `&H260213` (كانت القيم القديمة تُفكَّك ذهبياً بخطأ
  ترميز BGR).
- **المصغرات** (`thumbnails.py`): تدرج الخلفية يُقرأ من الثيم بدل قيم
  صلبة، والشارة صارت بنفسجية تلقائياً.

### تغيّر — إعادة توليد الأصول بالهوية الجديدة
- 4 خلفيات (`assets/backgrounds/`) + **10 مخططات** مكتبة (v2.6 diagrams
  بالثيم الجديد) + **3 مخططات قديمة** معاد تلوينها (systeme-immunitaire،
  male-reproductive-system، adn-vers-proteine) + **4 مصغرات** مثال
  الدرس الأول + ملف `.ass` المثال — الكل بلا أي أثر للهوية القديمة
  (باستثناء سجل التغييرات التاريخي نفسه).

## [2.6.0] — 2026-12-02 — مكتبة المنهاج U8: الكتاب المدرسي يصبح عناصر جاهزة

> تحويل محتوى كتاب SVT الرابعة علوم تجريبية (CNP تونس 2010) — الملف
> المرفوع `manuelle_scolaire_svt_4scs_exper.pdf` — إلى مكتبة عناصر قابلة
> لإعادة الاستخدام تغذّي خط إنتاج الفيديو مباشرة، مع ملء كل فراغات
> الأصول في المحاور الخمسة: بنّاؤون جدد + مخططات جديدة + فصول جاهزة.

### أُضيف — U8 مكتبة المنهاج (وحدة جديدة كلياً)
- **`library/curriculum/`**: 15 ملف فصل يغطي الكتاب كاملاً (المحور 1
  التكاثر ×3 · الوراثة ×2 · التطور ×1 · الفيزيولوجيا العصبية ×5 ·
  المناعة ×4) — كل ملف يحمل: الأهداف الرسمية للكتاب، أسئلة الانطلاق،
  107 مصطلحات عربي/فرنسي بالتعريفات (من مسرد الكتاب)، المفاهيم بتجسيد
  بصري مقترح، 62 حقيقة موثقة المصدر بدرجة ثقة، خطة مشاهد كاملة (111
  مشهداً) مرتبطة بمعرّفات أصول U7 الجاهزة، و45 سؤال تقييم باك مع
  التصحيح والتعليل.
- **`library/schemas/chapter.schema.json`**: مخطط تحقق كامل لملف الفصل
  (Draft-07) — الأنماط والحدود والقيم المعدودة.
- **`scripts/curriculum.py`** (CLI جديد بلا اعتماديات): `list` ·
  `info <chapter>` · `validate` (فحص الفصول والبرنامج وربط الأصول) ·
  `export <chapter> --to` (يولّد lesson.json + brief.md معبأة لخط
  الإنتاج) · `coverage` (تغطية أصول U7 عبر الفصول: 40/43).
- **`library/curriculum/programme-4scs.json`**: خريطة البرنامج الرسمية
  (المحاور × الفصول × الصفحات × المدد × الأصول) للتصفح الآلي.
- **تكامل مُثبت آلياً**: تصدير الفصول الـ15 كلها يمرّ بفاحص الاستوديو
  `scripts/curriculum.py export … && scripts/validate.py lesson.json`
  — 15/15 PASS (تطابق lesson.schema.json: references/misconceptions/
  objectives/facts/concepts بمطابقة قوائم التعداد تلقائياً).

### أُضيف — مكتبة 3D (U1): 11 بنّاءً جديداً (30 ← 41)
- **`engines/blender/library/reproduction.py`** (وحدة جديدة — 5 بنّائين):
  الجهاز التناسلي الأنثوي (رحم + بوقان مهدبان + مبيضان + مثانة للسياق)،
  مقطع المبيض بخمسة أطوار جريبية وجسم أصفر، جريب دي غراف الناضج مطابق
  لمخطط الكتاب (أغلفة + جوف + تلة بيضية + منطقة شفافة)، الإلقاح بأربع
  وضعيات `--stage approach|contact|fusion|cortical` مع
  `animate_fertilize(t)` (ردّ قشري متوهج يصدّ النطاف الفائضة)، والأطوار
  الجنينية الأولى `--stage zygote|2cell|4cell|morula|blastocyste`
  بنواتين مشيجيتين بلونين لشرح استرجاع 2n=46.
- **`engines/blender/library/neuro.py`** (وحدة جديدة — 4 بنّائين):
  المشبك الكيميائي بأربع حالات `--stage resting|arrival|exocytose|binding`
  (حويصلات زجاجية، جزيئات ناقلة كهرمانية، مستقبلات تخضرّ عند التثبيت)،
  المفصل العصبي-العضلي (بصلات متفرجة فوق ليف بأثنات تحت عصبية)، القسيم
  العضلي `--stage rest|contracted` مع `animate_contract(t)` لانزلاق
  الأكتين/الميوسين (خطّا Z، رؤوس كهرمانية)، وقوس المنعكس العضلي كامل
  الحلقة (فراشة نخاعية رمادية، مسار حسي سماوي ← مشبك مركزي مرجاني ←
  مسار محرك كهرماني ← ليف عضلي).
- **`engines/blender/library/genetics.py`** (وحدة جديدة): النمط النووي
  `build_karyotype(sex, show_homing)` — 23 زوجاً بصفّين بأطوال متناقصة،
  الزوج الجنسي `--sex xy|xx`، والسنتروميرات متوهجة؛ `show_homing` يلوّن
  الأبوي/الأمي لدروس الطرز.
- **`immunity.py`** — بنّاء **معلّقات الذات** `build_mhc_marker(kind)`:
  `self` = خلية جسمية بـCMH-I وببتيد ذاتي أخضر، `apc` = خلية عارضة
  بأقدام كاذبة تعرض ببتيداً ميكروبياً مرجانياً على CMH-II — الدرس
  الافتتاحي لمحور المناعة (الذات واللاذات).
- **`eduai_materials.py`** — مفتاحا THEME الجديدان `neuro` (#A78BFA
  بنفسجي عصبي) و`muscle` (#FF7B5C مرجاني عضلي): ترميز لوني دلالي
  متصل عبر دروس المحور الرابع.

### أُضيف — مخزن أصول U7: 22 أصلاً جديداً (21 ← 43)
- **12 نموذجاً 3D**: appareil-feminin · ovaire-coupe · follicule-de-graaf ·
  fecondation · premiers-stades-embryon · neurone (حصاد بنّاء U1 القديم
  لتغطية الكتاب) · synapse · jonction-neuromusculaire · sarcomere ·
  arc-reflexe-myotatique · caryotype · marqueurs-soi-cmh — كلها بـbuild.py
  جاهز (`--stage`/`--sex`/`--kind` حيث يلزم + `--engine cycles` للـCPU).
- **10 مخططات Remotion SVG** (1920×1080 RTL عربي+فرنسي، بنفس هوية v2.5):
  cycle-sexuel-feminin (منحنيات LH/FSH/الإستروجينات/البروجسترون + شريط
  بطانة الرحم + محطات الجريبات) · contraception-methodes (6 بطاقات بآليات
  ومقارنة) · procreation-medicale (مراحل FIVETE الخمس) ·
  brassage-genetique (التصالب + المقعد التزاوجي 9:3:3:1) ·
  arbre-genealogique (ثلاثة أجيال برموز دولية وحساب احتمالات) ·
  arbre-phylogenetique (سلف مشترك وعقد صفات مبتكرة وتماثلات) ·
  potentiel-action (المنحنى بقيم الكتاب: −70/−50/+30 mV بأربع مراحل) ·
  regulation-pression-arterielle (المنعكس الضاغط بحلقة مغلقة) ·
  reponse-immunitaire-deux-voies (LT4 محورية تغذي المسارين) · cycle-vih
  (تسع محطات من التثبّت CD4 إلى التبرعم).
- كل الأصول بمصادر مزدوجة: مرجع الكتاب المدرسي بالصفحات (في notes) +
  روابط OpenStax مُتحقَّق منها فردياً (A&P 2e ch.10/12/20/27 · Biology 2e
  ch.11/12/13/18/20/43 · §42.2 — أُضيفت لمجموعة §6/§8/§11/§14/§15/§21/§22
  وMicrobiology §4/§6/§17 المحققة في v2.5).

### أُصلح
- **دقة علمية**: عتبة كمون العمل في مخطط potentiel-action ضُبطت على −50 mV
  (قيمة تسجيلات الكتاب ص 182) بعد مسودة أولى بـ−55 — كل القيم
  (−70/−50/+30 mV) تطابق الكتاب الآن.
- **توحيد التسمية**: معرّف أصل الجريب الناضج `svt-humain-follicule-de-graaf`
  بالإملاء الفرنسي في المعرّف والمسار والفصول (كان مسار المجلد
  بالإنجليزية) — كشفه فاحص الربط في `curriculum.py validate`.

### المولّدات (تُسلَّم مع الحزمة لإعادة البناء)
- `scripts/eduai_v26_assets.py` (22 dossier d'assets) ·
  `scripts/eduai_v26_diagrams.py` (10 SVG بمعايير الهوية) ·
  `scripts/eduai_v26_curriculum.py` (15 فصلاً + البرنامج + المخطط).

## [2.5.0] — 2026-12-01 — حزمة المناعة ومواضيع الأحياء (توسعة المكتبتين)

> يبني فوق v2.4 دون أي تغيير كسري: مكتبة 3D (U1) تنتقل من 16 إلى 30
> بنّاءً، ومخزن الأصول المحفوظة (U7) من 5 إلى 21 أصلاً مُحقَّق المصادر
> جاهزاً للاستهلاك — أوسع توسعة للمحتوى العلمي منذ v2.0.

### أُضيف — مكتبة 3D (U1): 14 بنّاءً جديداً (16 ← 30)
- **`engines/blender/library/immunity.py`** (وحدة جديدة — 8 بنّائين):
  الجسم المضاد IgG (بنية Y: سلسلتان ثقيلتان + خفيفتان + موقعا ارتباط
  متوهجان)، اللمفاوية T (مستقبلات TCR مخروطية + محددات CD)، اللمفاوية B
  (مستقبلات BCR على هيئة جسم مضاد مصغّر + جزيئات MHC-II)، البلعم الكبير
  (كتلة أميبية بفصوص وأقدام كاذبة وحويصلات هضمية)، الفيروس المغلف (قفيصة
  عشرونية داخل غلاف زجاجي + أشواك طويلة HA وقصيرة NA + قطع ARN)،
  البكتيريا العصوية (جدار + نيوكليويد بلا غلاف + بلازميدات حلقيقية +
  سياط وأهداب، بمعامل `detail="full"|"lite"`)، مشهد البلعمة بأربع وضعيات
  `--stage approach|bound|engulfing|digest` مع دالة `animate_engulf(t)`
  للدورة كاملة، والعقدة اللمفية (محفظة + قشرة بجريبات + نخاع + أوعية
  واردة ووعاء صادر من السرة).
- **`engines/blender/library/molecular.py`** (وحدة جديدة — 3 بنّائين):
  لولب ADN المزدوج (درجات بلوني الزوج A=T / G≡C مع `animate_rotate(t)`
  تدوّر المواقع والاتجاهات دون parenting)، تصنيع البروتينات (ريبوسوم
  بوحدتين + ARNm بنيوكليوتيدات ملونة + ARNt بمضاد UAC لرمز البدء AUG +
  `animate_translocate(t)` لانزلاق الريبوسوم)، والفعل الأنزيمي بنموذج
  المفتاح والقفل بثلاث حالات `--stage free|complex|products` مع
  `animate_reaction(t)` (اقتراب → معقد ES → انقسام → نواتج).
- `cells.py` — بنّاء **البلاستيدة الخضراء**: محفظة زجاجية مزدوجة، جرانا
  بأقراص ثايلاكويدية متوهجة تصلها صفيحات، حبيبتا نشا، DNA حلقي
  وريبوسومات (درس التصنيع الضوئي).
- `phenomena.py` — بنّاء **الانقسام الاختزالي** بسبع مراحل (prophase-1
  بتصالب وقطعة معاد تدويرها أبوي↔أمي → telophase-2؛ الأبوي كهرماني
  والأمي أخضر في كل مرحلة) وبنّاء **التبادلات الغازية الحويصلية**
  (ثلاث حويصلات + شعرة دموية بكريات حمراء مبططة + جسيمات O2/CO2
  بعبور دوري `animate_exchange(t)` بطور مزاح لكل جسيم).
- `eduai_materials.py` — مفتاحا THEME الجديدان `immunity` (أزرق ثلجي
  #6BC7FF لخلايا المناعة) و`pathogen` (مرجاني #FF5C7A للعوامل الممرضة):
  فصل لوني دلالي يقرأه التلميذ فوراً — خلية زرقاء = مدافع، كتلة مرجانية
  = مُمْرِض.

### أُضيف — مخزن الأصول U7: 16 أصلاً جاهزاً (5 ← 21)
- **فصل المناعة** `library/svt/humain/systeme-immunitaire/` (9 أصول):
  anticorps، lymphocyte-t، lymphocyte-b، macrophage، virus، bacterie،
  phagocytose، ganglion-lymphatique (8 نماذج 3D) + مخطط Remotion عام
  موسوم «الجهاز المناعي — نظرة عامة» (barrières → innée → adaptative).
- **بيولوجيا خلوية** `library/svt/biologie-cellulaire/` (5): adn،
  synthese-proteines، action-enzymatique، meiose (4 نماذج 3D) + مخطط
  «من المورثة إلى البروتين» (نسخ ← ترجمة).
- **مواضيع مكمّلة**: البلاستيدة الخضراء (`biologie-vegetale/chloroplaste`)
  والتبادلات الغازية (`humain/systeme-respiratoire/echange-gazeux-alveolaire`).
- كل أصل يحمل manifestاً بمصادر OpenStax موثقة (Biology 2e §6/§8/§11/§14/§15/§42
  + A&P 2e §21/§22 + Microbiology §4/§6/§17 — روابط مُتحقَّق منها) وbuild.py
  جاهزاً بمعامل `--stage` حيث يلزم، وحالة `review/pending` تنتظر بوابة
  المراجعة العلمية — المجموع يغطي 34 فيديو مستقبلياً عبر reuseFor.

### أُصلح
- **`build_hormonal_axis` — KeyError كامن منذ v2.0**: مفاتيح الربط كانت
  بأسماء كاملة («Axis_Hypothalamus») بينما `node_objs` يفهرس بالأسماء
  القصيرة («hypothalamus») — أي مشهد للمحور الهرموني كان سينهار عند
  البناء. انكشف باختبار v2.5 الشامل للثلاثين بنّاءً (eduai_test_v25).

## [2.4.0] — 2026-12-01 — دروس بالفرنسية والإنجليزية (نظام لغات متعدد)

> قبل هذا الإصدار كانت خطوط الأنابيب تقرأ نص التعليق من `voiceover.ar` حصراً
> مهما كانت لغة الطلب — فكان كل فيديو يخرج بالعربية قسراً. الآن لغة الدرس
> قرار أولي موثق يقود كل المحركات حتى الترجمة والمصغرات.

### أُضيف
- **`scripts/lang_utils.py`** — مصدر الحقيقة الوحيد للغة: `resolve_lang()`
  يقرأ storyboard.voiceoverLanguage (ar/fr/en) مع هبوط آمن إلى
  `config → language.default → ar`، و`lang_preset()` يعيد وسم الصوت
  (ar-MSA/fr-FR/en-GB) والاتجاه (rtl/ltr) وwpm ومفتاح النص على الشاشة،
  و`glue_words()` قوائم كلمات الربط للترجمة (عربية/فرنسية/إنجليزية)،
  و`scene_field()` قراءة حقل لغوي من مشهد بلا هبوط صامت إلى العربية.
- حقل **`lesson.json.language`** (enum: ar/fr/en — اختياري، الافتراضي ar)
  وحقل `statementFr`/`statementEn` لصياغة الحقائق بلغة الدرس، وحقل `en`
  اختياري في keyTerms.
- **قواعد `language.presets`** في `config/video.properties.json`: لكل لغة
  وسم صوت واتجاه وwpm (130 عربي / 150 فرنسي وإنجليزي) ونمط ترجمة
  (rtl-bottom-cairo / ltr-bottom-cairo) وأسلوب المصطلحات.
- `languageKey` في voice.json (المفتاح القصير بجانب وسم الصوت الكامل).

### حُسّن — كلها تقرأ لغة الدرس بدل مفتاح «ar» الصلب
- `engines/voice/tts_generate.py` — `--lang` صار اختيارياً: بلا وسيط يقرأ
  لغة الدرس من الستوري بورد (fr → صوت fr-FR-Denise ونص voiceover.fr)،
  ويحذر من المشاهد الفارغة بمفتاح لغتها.
- `engines/voice/sync.py` — نص المشهد بمفتاح لغة الدرس + wpm من preset
  اللغة (لا 130 صلبة لكل اللغات).
- `engines/voice/sync_asr.py` — لغة Whisper من الستوري بورد تلقائياً،
  وممرر `lang` في كل سلسلة المحاذاة (norm_word/word_weight/align_to_script/
  repair_word_timings/spread_over_speech).
- `engines/mastering/subtitles.py` — كلمات الربط بلغة الدرس (fr: de/le/à…،
  en: the/of/to…)، ولاحقة الملفات `<slug>_<lang>.srt/.ass`، وفواصل لاتينية
  في BREAK_CHARS.
- `engines/mastering/master.py` + `qa_check.py` — مسارات الترجمة
  (soft-srt وburn-ass) وفحص QA بلغة الدرس.
- `engines/scene-generator/generate.py` — نص الشاشة والتعليق والقوالب
  (Remotion/Manim/preview.md) بمفتاح لغة الدرس مع بند اتجاه شرطي.
- `engines/social-export/thumbnails.py` — سطر الجذب بلغة الدرس.
- `scripts/validate.py` — فحص onScreenText/voiceover بمفتاح لغة الدرس،
  وصياغة الحقائق بلغة الدرس، و**ميزانية الكلمات تتمدد آلياً** بنسبة wpm
  (780–1000 عربي → 900–1150 فرنسي/إنجليزي).
- المخططات: `voiceoverLanguage` صار enum [ar, fr, en] بدل const "ar"،
  وonScreenText/voiceover يقبلان المفاتيح الثلاثة مع إلزام دلالي بالمفتاح
  المطابق للغة (validate.py)، وvoice.schema يقبل fr/en.
- AGENTS.md §1/§6/§7 — سياسة اللغة الثلاثية: القرار عند /analyze،
  مفاتيح النص، الخطوط الموحدة (Cairo/Tajawal يحملان المحرفين)، والاتجاه
  والأسهم لكل لغة.
- الوكلاء والأوامر (svt-editor، storyboard-architect، voice-engineer،
  mastering-engineer، motion-designer، manim-animator،
  scientific-reviewer + أوامر new-lesson/analyze/storyboard/voice/
  style-guide) — تعليمات لغوية شرطية بدل «عربية فصحى دائماً».
- القوالب (lesson-brief، voiceover، storyboard.preview) و`config/brand.md`
  — حقل اللغة وسرعة القراءة وقواعد الاتجاه بحسب اللغة.
- profile `burned-ar` — الاسم تاريخي والوصف محدّث: ترجمة محروقة بلغة
  الدرس أياً كانت.

### توافقية
- كل الدروس العربية القائمة (voiceover.ar + voiceoverLanguage=ar أو غيابه)
  تعمل بلا أي تغيير — القيمة الافتراضية ar في كل مكان.
- `voice.json` القديمة بلا `languageKey` تستمر بالعمل (تُشتق من الستوري بورد).

## [2.3.0] — 2026-11-29 — التحويل الاحتياطي الآلي للمزود

### أُضيف
- **`scripts/provider-fallback.py`** — محرك التحويل الاحتياطي: فحص فعلي
  (طلب توكن واحد) لكل مزود وتصنيف دقيق (رصيد 402 / مفتاح 401-403 / حد
  429 / موديل 404 / خدمة 5xx / انقطاع)، ثم تحويل آلي لأول مزود مجاني سليم
  أو قائمة تفاعلية للاختيار. أوضاع: `menu` (افتراضي) و`check` و`list --json`
  و`auto --chain` و`switch` و`watch` (مراقبة مستمرة ≥ 5 دقائق بسجل).
  يبدّل بنفس آلية switch-provider حرفياً (opencode.json + 11 وكيلاً) مع
  نسخة احتياطية `opencode.json.fallback-bak`، ويتعرف على الأسماء المستعارة
  (`opencode/`→console و`google/`→gemini)، ويتيح تجاوز نقاط النهاية
  بمتغيرات `EDUAI_BASE_*`، ولا يعتمد إلا مكتبة النظام القياسية.
- **`.opencode/command/fallback.md`** — أمر `/fallback` داخل opencode:
  قائمة مرقمة بالخيارات المفحوصة + انتظار اختيار المستخدم + تطبيق فوري
  (مع مسار «تلقائي» بكلمة واحدة).

### حُسّن
- `docs/FREE-MODELS.md` — قسم كامل للتحويل الاحتياطي: الاستعمال، طريقة
  الفحص، سلسلة الأولوية (console→groq→gemini→openrouter→ollama)، والحدود
  الصادقة (لا تبديل موديل جلسة قائمة من خارجها — الإعدادات الدائمة + /models).
- `README.md` — أمر `/fallback` في جدول الأوامر وصفّا استكشاف أخطاء جديدان
  (429 و402) وإشارة التخصيص.
- `.opencode/command/doctor.md` — يوجّه نحو `/fallback` عند تعطل المزود.
- `.gitignore` — سجل المراقبة والنسخة الاحتياطية للإعدادات.

## [2.2.0] — 2026-11-28 — دمج تقنيات wezz-2d-story (تحليل وتبنٍّ انتقائي)

> التحليل الكامل والمبررات: `docs/UPGRADE-v2.2.md`

### أُضيف
- **`engines/voice/sync_asr.py`** — مزامنة بالاستماع الفعلي لا بالتخمين:
  faster-whisper (VAD + هبوط GPU→CPU) → openai-whisper → silencedetect
  (توزيع كلمات النص على فترات الكلام الحقيقية) → التوزيع التناسبي.
  محاذاة difflib للنص العربي + إصلاح كامل لأمراض توقيتات Whisper
  (كلمات صفرية/مدسوسة/ممدودة). وضع `voiceover.wav --update-storyboard`
  يوزّع التسجيل الكامل على المشاهد ويصحح أزمنة الستوري بورد.
- **`engines/mastering/sfx.py`** — محرك مؤثرات تعليمي: 16 مؤثراً إجرائياً
  بـ numpy/scipy (اختياري) من `sfx_events.json` → `master/sfx-bed.wav`
  يمزجه master.py تلقائياً؛ بقواعد لباقة (لا تكرار فوري، سقف ذروة 0.30).
- **`engines/mastering/fetch_sfx.py`** — جلب مؤثرات CC0/ملكية عامة من
  Openverse وWikimedia بلا مفاتيح + سجل تراخيص `licenses.json`.
- **`engines/mastering/qa_check.py`** — بوابة جودة ما قبل النشر: مدة
  الفيديو/الصوت، yuv420p، وسوم bt709، مسار صوتي، LUFS (ebur128)،
  أسطر الترجمة، كلمات مدسوسة/مجمدة، قطع الجملة الأخيرة، الخط الزمني،
  و`--sheet` لوحة مصغرات و`--frames` عدّ إطارات.
- **`scripts/ffmpeg_util.py`** — اكتشاف ذكي: PATH → winget → node_modules؛
  تستعمله sync/sync_asr/master/sfx/fetch_sfx/qa_check/export.
- **`scripts/cutout.py`** — قص أشكال الكتاب المدرسي (floodFill رباعي
  الزوايا + أجزاء بنقطة ارتكاز JSON) لإدخالها في Remotion.
- **`assets/music/`** — سرير موسيقي جاهز: حلقة محيطية مولَّدة إجرائياً
  (`bed-ambient-loop.mp3`، 48 ث، دورية رياضية تامة بلا نقر عند التكرار)
  + دليل مصادر CC0/PD موثّق (Pixabay/FMA/Musopen/Openverse/Chosic/…) مع
  مقابض `gainDb`/`duckingDb` + قالب `music-license.template.md`.

### حُسّن
- **`subtitles.py`** — تجزئة واعية بالعرض (`--maxchars 42`): لا نهاية سطر
  على كلمة ربط عربية، دمج الأيتام، إعادة توازن ذيل الكلمتين، نافذة قراءة
  دنيا بلا تراكب. واحترام `sceneStart` الفعلي من sync_asr.
- **`master.py` + `export.py`** — كل نسخة نهائية تخرج `yuv420p` موسومة
  `bt709` (يمنع بهتان/انزياح الألوان)، ودمج `sfx-bed.wav` عند وجوده.
- **`sync.py`** — يحمي نتائج sync_asr من الدوس عليها (`--force` للإلغاء).
- **`scripts/setup.ps1`** — كشف بايثون حقيقي (يتجاهل وهم WindowsApps)،
  Refresh-Path بعد winget، رؤية ffmpeg المنصب عبر winget، pip لا يثبّت
  إلا الناقص، وخيار `-Install` جديد.
- **`requirements.txt`** — تبعيات v2.2 الاختيارية موثقة (تدهور رشيق).

### وُثّق
- `docs/UPGRADE-v2.2.md` — تحليل wezz-2d-story كاملاً: المبادئ الهندسية،
  الفجوات الثماني في v2.1، التسع تحسينات المدمجة، وما استُبعد ولماذا.
- `pipelines/07-voice.md` و`pipelines/08-mastering.md` — الخطوات والأوامر
  الجديدة (sync_asr أولاً، سرير المؤثرات، بوابة qa_check قبل النشر).

## [2.1.0] — 2026-11-28 — النسخة المتكاملة المُعاد ترتيبها

### أُضيف
- `scripts/setup.ps1` — فحص وتجهيز البيئة على ويندوز بأمر واحد (أدوات + تبعيات + تحقق).
- `scripts/setup.sh` — نفس الدور على لينكس/macOS/Git Bash.
- `scripts/switch-provider.ps1` — نسخة PowerShell لتبديل المزود، تعمل دون Git Bash.
- `QUICKSTART.md` — أسرع طريق من صفر إلى أول فيديو.
- `INSTALL-WINDOWS.md` — دليل التنصيب المفصل على جهاز ويندوز.
- `requirements.txt` + `.env.example` + `.gitignore` — تبعيات وأسرار وملفات تجاهل موثقة.
- معاينات بلا GPU: كل سكربتات بناء الأصول تقبل `--engine cycles` (رندر على المعالج)
  و`--res <نسبة>` — تعمل حتى في RDP والأجهزة الافتراضية (تُتاح عبر `EDUAI_ENGINE` أيضاً).

### أُصلح
- **engine/blender/library/organs.py** — `_tube()`: نقطة Bezier في Blender API تأخذ
  3 إحداثيات `(x,y,z)` لا 4 — كان الإسناد `(*co, 1.0)` يُسقط بناء الأصول الأنبوبية
  (البربخ، الطرق المنوية، الحويصلات المنوية) بخطأ
  `ValueError: sequences of dimension 0 should contain 3 items, not 4`.
- **scripts/library.py** — أمر `export`: كان ينسخ ملف `asset.json` نفسه بدل مجلد
  الأصل (`NotADirectoryError: WinError 267`)؛ الآن ينسخ المجلد كاملاً ويطبع عدد الملفات.
- **engines/blender/eduai_materials.py** — فرع توافق Blender 3.x في `make_emissive`:
  `tuple * float` كان سينهار لو نُفِّذ؛ صار ضرباً لكل مكوّن. وأُضيف `render_still()`
  مع تحويل تلقائي إلى Cycles-CPU عند غياب سياق GPU.
- **scripts/switch-provider.sh** — قائمة وكلاء التنفيذ كانت تفتقد وكلاء v2 الثلاثة
  (voice-engineer / mastering-engineer / social-exporter) فبقوا على موديلهم القديم
  بعد التبديل؛ الآن يشمل الوكلاء الأحد عشر كاملين.

### وُثّق
- الانهيار الأصلي `EXCEPTION_ACCESS_VIOLATION / No OpenGL vendor detected` أثناء
  المعاينة: مشكلة سياق OpenGL في RDP/VM — الحل `--engine cycles` أو `EDUAI_ENGINE`.
  (قسم استكشاف الأخطاء في `engines/blender/README.md`).

## [2.0.0] — 2026-11 — الاستوديو الاحترافي المتكامل

- الوحدات الست: مكتبة 3D علمية (16 بنّاء) • مكتبة موشن غرافيك (18 مكوّناً) •
  محرك تعليق صوتي رباعي اللغات متزامن كلمة-بكلمة • مولد مشاهد آلي •
  إتقان صوتي/مرئي (موسيقى، مؤثرات، SRT/ASS، نسخ مطبّعة LUFS) •
  تصدير اجتماعي لأربع منصات مع مصغرات.
- الوحدة السابعة: مكتبة الأصول التشريحية القابلة لإعادة الاستخدام
  (`library/` + CLI `scripts/library.py` + أوامر `/library` و`/save-asset`)
  بمصادر علمية محققة (OpenStax) وخريطة إعادة استخدام لكل أصل.
- هوية الإصدار مضبوطة بأقرار المستخدم: **hybrid / svt / semi**.
- الوكلاء صاروا أحد عشر، والأوامر أربعة عشر، ودرس مرجعي كامل في `examples/`.

## [1.0.0] — 2026-11 — النسخة الأولى

- قالب OpenCode بأربعة محركات: SVT الذكي، مولد الستوري بورد، Motion 2D (Remotion)،
  الرسوم العلمية (Manim) — لاحقاً أُضيف Blender 3D ومحرك المراجعة والرندر.
- مخططات JSON صارمة + `scripts/validate.py` + بوابات بشرية بين المراحل.
- الهوية البصرية: كحلي `#0A1930` / سماوي `#00D1FF` / خطوط Cairo وTajawal.
