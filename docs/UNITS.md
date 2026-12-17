# دليل وحدات الإصدار الثاني — U1 → U8

> **EDUAI Motion Studio v2** — الاستوديو الاحترافي المتكامل.
> الهوية المعتمدة (`config/studio.properties.json`): الأسلوب البصري **hybrid**
> (مزج Remotion + Manim + Blender تحت هوية موحدة)، المجال **svt** (المنهاج
> التونسي)، الأتمتة **semi** (الروتين آلي، القرارات الحاسمة بشرية).

## خريطة الوحدات

```
                    ستوري بورد معتمد (بوابة بشرية)
                              │
              ┌───────────────┼────────────────┐
              ▼               ▼                ▼
        U4 Scene Gen     U3 AI Voice      (بناء المشاهد v1)
        هيكل Sxx-*/      voice/Sxx.mp3          │
        scene.json       + voice.json           ▼
              │               │            render/scenes/ + merged.mp4
              └───────┬───────┘                │
                      ▼                        ▼
              KineticText/ترجمة ←────── U5 Mastering
                                           master/ نسخ مطبّعة
                                                │
                                                ▼
                                      U6 Social Export
                                social/ 4 صيغ + مصغرات
```

الوحدتان 1 و2 (المكتبتان) تغذيان مرحلة البناء: نماذج 3D جاهزة ومكوّنات
موشن غرافيك جاهزة — قبل أي إنشاء جديد. والوحدة 7 (U7) تُغلق الدائرة:
كل جاهز يُبنى مرة واحدة يُحصَد إلى مخزن الأصول المُحقّقة ليعاد استعماله
في كل الدروس القادمة — **هذه هي الميزة التراكمية للاستوديو**.

## U1 — Scientific 3D Engine (مكتبة)

- **الموقع**: `engines/blender/library/` — الفهرس: `LIBRARY.md`
- **المحتوى**: **56 بنّاءً بارامترياً** — 41 حتى v2.6 (أعضاء/خلايا/ظواهر/مناعة/جزيئية/تناسلي/عصبي/وراثة) + **v3.7: `geology.py` بعشرة بنّائين** (بنية الأرض بمقطع ربعي، بركان بطور ثوران، حدود صفائح بثلاثة أنماط مع animate_drift، طيات وتصدعات، عمود طبقي بسطح عدم توافق، شبكات بلورية nacl/cubic/graphite، أحافير أمونيت/ثلاثي الفصوص، عينات صخرية بأنواعها الثلاثة، أمواج زلزالية) + **v3.7: `bio_advanced.py` بخمسة** (متقدرة بأعراف، غشاء بلازمي بنقلين متحركين، تضاعف ADN بمراحله الثلاث، استنساخ، نموذج نظام بيئي) — عقد موحد {objects, center, animate_*} وبذرة ثابتة.
- **العقد**: ناتج موحد `{objects, center, animate_*}` — بذرة ثابتة — لا نصوص
  داخل 3D — مواد من `eduai_materials` حصراً (v3.7: مفتاح `geology` = برتقالي 60٪
  لنطاق الجيولوجيا — مطابق theme.json وManim).
- **الأداء (v3.7)**: `render_profiles.json` (draft/standard/final) عبر
  `render_settings(profile=…)`، و`detail="lite"` في البنّائين الثقيلين،
  و`library/preview_grid.py` يولّد مصغّرات كل البنّائين دفعة واحدة.
- **الاستدعاء**: `from library.organs import build_testis` بعد إضافة
  `engines/blender` إلى `sys.path`.

## U8 — Curriculum Library (مكتبة المنهاج) — v2.6

- **الموقع**: `library/curriculum/` — الفهرس: `programme-4scs.json` ·
  الفصول: `chapters/t*-*.json` (15 ملفاً) · المخطط: `library/schemas/chapter.schema.json`
- **الفكرة**: تحويل محتوى الكتاب المدرسي SVT 4ème Sciences expérimentales
  (CNP 2010) إلى عناصر قابلة لإعادة الاستخدام — كل فصل ملف JSON يحمل
  الأهداف والأسئلة والمفردات (عربي/فرنسي مع التعريف) والمفاهيم بتجسيد
  بصري مقترح والحقائق الموثقة بخطوة الثقة وخطة مشاهد مرتبطة بمعرّفات
  أصول U7 وأسئلة تقييم باك مع التصحيح.
- **الأرقام**: 5 محاور × 15 فصلاً · 107 مصطلحات · 62 حقيقة موثقة ·
  111 مشهداً مقترحاً · 45 سؤال تقييم · 40/43 أصلاً من U7 مستعملة.
- **الأداة**: `python scripts/curriculum.py` — `list` / `info <id>` /
  `validate` / `export <id> --to output/<slug>/` (يولّد lesson.json
  وبrief.md جاهزين لخط الإنتاج) / `coverage`.
- **الاستدعاء من الإنتاج**: بعد `/analyze` أو قبلها — التصدير يختصر مرحلة
  جمع المعلومات بالكامل: المدير يعدّل ويضيف صوته البيداغوجي بدل البناء
  من الصفر.

## U2 — Motion Graphics Library (مكتبة)

- **الموقع**: `engines/remotion2d/src/components/` — الفهرس: `src/library/library.json`
- **الجديد في v2.2** (حزمة v3.7 — 6 مكوّنات): `GeoTimeline` (السجل الجيولوجي
  بحقب وأعمار Ma)، `RockCycle` (دورة الصخور بأسهم عمليات دائرية)،
  `StratColumn` (عمود طبقي بسطح عدم توافق)، `PedigreeChart` (شجرة عائلية
  بمربعات/دوائر وحاملين)، `PunnettSquare` (échiquier تهجين بتظليل)،
  `PhylogenyTree` (cladogramme بشارات خصائص مشتقة).
- **الجديد في v2** (5 مكوّنات): `TransitionStack` (5 انتقالات + مساعد
  `afterTransition`)، `BarChart` (أعمدة RTL)، `LineChart` (رسم تدريجي + عتبة)،
  `ComparisonSplit` (مقارنة جانبية RTL)، `KineticText` (كاريوكي متزامن مع
  voice.json).
- **المجموع**: 25 مكوّناً مصنفاً في 8 فئات (عناوين/مخططات/مقارنات/رسوم
  بيانية/تزامن/هيكل/انتقالات/وسائط).

## U3 — AI Voice Engine

- **الموقع**: `engines/voice/` — الأدوات: `tts_generate.py` + `sync.py`
- **أربع لغات**: فصحى (الافتراضية للشرح) + دارجة تونسية (Hook/خاتمة فقط) +
  فرنسية + إنجليزية — **v2.4**: دروس fr/en كاملة؛ لغة الدرس تُقرأ تلقائياً من
  `storyboard.voiceoverLanguage`.
- **المزودون**: edge-tts مجاني (افتراضي) / تسجيل بشري (الدرجة الأولى) /
  ElevenLabs (للدارجة الأصيلة) — راجع `providers.md`.
- **المزامنة**: توقيتات كلمة-بكلمة (فعلية من الصوت أو تقديرية بالمعادلة)
  تستهلكها `KineticText` والترجمة.
- **البيان**: `voice/voice.json` وفق `schemas/voice.schema.json`.

## U4 — Scene Generator

- **الموقع**: `engines/scene-generator/generate.py`
- **الوظيفة**: ستوري بورد معتمد ← هيكل إنتاجي لكل مشهد: `scene.json` مطابق
  للمخطط + `preview.md` (بطاقة المشهد) + stub كود حسب المحرك + تسجيل تلقائي
  لتركيبات Remotion في السجل المركزي.
- **الحماية**: يتوقف إن لم تكن كل المشاهد `approved` — بوابة الموافقة البشرية
  خط أحمر.
- **الجدارة**: يتحكم في المدة (durationSeconds/Frames + أوامر جاهزة) والحركات
  (TODO موجّه + ربط الانتقالات) والعناصر (استيرادات فعلية من assets).

## U5 — Audio & Video Mastering

- **الموقع**: `engines/mastering/` — الأدوات: `master.py` + `subtitles.py` + `profiles.json`
- **الخط**: تركيب صوت المشاهد على أزمنتها الدقيقة (adelay) ← موسيقى بـ
  sidechain ducking ← loudnorm (-16 LUFS / قمة -1 dB) ← نسخ متعددة
  (1080p/720p/محروقة الترجمة).
- **الترجمة**: SRT خارجي + ASS بخط Cairo للمواقع RTL — متزامنة من توقيتات U3.
- **ملفات الإتقان**: standard / clean / burned-ar.

## U6 — Social Media Export

- **الموقع**: `engines/social-export/` — الأدوات: `export.py` + `thumbnails.py` + `metadata.json` + `config/social.formats.json`
- **الصيغ**: YouTube 16:9 كما هي، Facebook 720p (محروقة الترجمة)، Reels وTikTok
  عموديان 9:16 بإعادة تأطير blur-pad + مناطق آمنة.
- **المقطع المختصر**: اختيار ذكي بأنواع المشاهد (intro+outro دائماً) حتى سقف
  المنصة — بلا إعادة إنتاج.
- **المصغرات**: قالب SVG بالهوية → PNG (rsvg-convert أو Chromium/Playwright).
- **النشر**: قوالب بيانات لكل منصة — **لا رفع آلي إطلاقاً**.

## U7 — Anatomical Asset Library (مخزن الأصول المُحقّقة — جديد v2.1)

- **الموقع**: `library/` — الفهرس المولّد: `library/INDEX.json` — المخطط:
  `library/schemas/asset.manifest.schema.json` — الميثاق: `library/README.md`
- **الفلسفة**: U1/U2 مكتبتا كود (بنّاؤون ومكوّنات)، وU7 مخزن **أصول نُشرت
  بعد مراجعة علمية** — كل أصل بنى مرة واحدة ويُستهلك في أي فيديو قادم:
  بنية الخصية، تنظيم الأنبوب المنوي، التكوين النطفي، مسار النطائف،
  الوظيفة الإفرازية للخصية… بلا إعادة بناء.
- **بنية الأصل**: `asset.json` (هوية + بنّاء + إصدار SemVer + حالة
  draft/review/validated + مصادر https + خريطة reuseFor) + `build.py`
  يستدعي بنّاء U1 + ناتج البناء + معاينة PNG.
- **الشروع**: 21 أصلاً في 7 فصول (16 منها أُضيفت في **v2.5**: المناعة
  9 — جسم مضاد/لمفاويات/بلعم/فيروس/بكتيريا/بلعمة/عقدة + مخطط عام،
  بيولوجيا خلوية 5 — ADN/تصنيف البروتينات/فعل أنزيمي/انقسام اختزالي
  + مخطط من المورثة إلى البروتين، بلاستيدة خضراء وتبادلات غازية) —
  الأصل المُورّث من الدرس المُحقّق validated، والجديد بانتظار بوابة
  المراجعة (review/pending).
- **الأوامر**: `/library` للاستعراض و`/save-asset` للحصاد، والـ CLI:
  `python scripts/library.py list | info | validate | index | export | stats`
  (+ فلاتر `--level` و`--domain` منذ v3.9).
- **قواعد**: أصل validated لا يُعدّل إلا بإصدار جديد — بلا مصدر لا يخرج
  من draft — INDEX.json مولّد حصراً — بوابة المراجعة البشرية خط أحمر.

## U9 — بنك صور الكتاب المدرسي (مكتبة)

- **الموقع**: `library/manuel/4eme-sciences-experimentales/svt/<chapitre>/`
  (v3.9: أعيدت الهيكلة من `library/manuel/<chapitre>/` إلى البنية
  بالمستوى والمادة — نفس المحتوى والمعرفات)
- **المحتوى**: 482 صورة من الكتاب المدرسي SVT 4ème Sc. Exp. (CNP 2010)
  موزعة على 15 فصلاً، كل صورة مسجلة (صفحة، نوع fr+ar، وصف fr+ar، أبعاد)
- **الأداتان**: `scripts/manuel_images.py` (بحث/لوحات) وباني اللوحات
  `build.py` لكل فصل عبر `engines/blender/library/plates.py`
- **علاقتها بـ U11**: نفس المخطط ونفس الباني — الكتب الجديدة تدخل
  بالماسح `engines/textbook-scanner/` إلى نفس الشجرة.

## U10 — المرجع الأكاديمي (محرك + وكيل) — v3.9

- **الموقع**: `engines/reference-export/` · الوكيل `academic-reference` ·
  الأمر `/academic-reference` · المخطط `schemas/reference.schema.json`
- **الفكرة**: مرجع أكاديمي PDF مختصر (1-2 صفحة A4) بهوية charte 2026
  يرفق بمنشور الفيديو في صفحة EDUAI Learning على فيسبوك: ملخص، 3-8
  مصطلحات، 3-10 أرقام موثقة المصدر، مرساة المنهاج، مراجع https.
- **القاعدة الحاكمة**: لا حقيقة بلا مصدر من lesson.json — المحرر وكيل
  لا مؤلف.
- **الناتج**: `output/<slug>/social/reference/<slug>_reference_<lang>.pdf`
  (عربي RTL / فرنسي / إنجليزي) — مثال جاهز في الدرس المرجعي.
- **الاعتماديات**: `pip install -r engines/reference-export/requirements.txt`
  (reportlab + arabic-reshaper + python-bidi).

## U11 — ماسح الكتب المدرسية (محرك) — v3.9

- **الموقع**: `engines/textbook-scanner/scan.py` · الأمر `/scan-textbook` ·
  الخط الوثائقي `pipelines/11-textbook-scan.md`
- **الفكرة**: كتاب مدرسي ممسوح ضوئياً (PDF عربي/فرنسي) → أصول
  reference-image في `library/manuel/<niveau>/<matiere>/<chapitre>/`
  حسب المستوى ومادة التخصص.
- **الدورة**: render (PyMuPDF/pdftoppm/يدوي) → chapter (فصول من الفهرس)
  → crop (اقتصاص أشكال بالنسب المئوية) → annotate (النوع + وصف fr/ar
  بالموديل الموحّد VL) → finalize --install (بوابة: لا وصف ناقص؛ توليد
  asset.json + build.py؛ library.py validate + index آلياً).
- **المبدأ المعماري**: منطقة تحضير خارج المكتبة — المكتبة لا تحتضن
  مانييفستاً ناقصاً أبداً.

## Deep Agent — التدقيق العميق والتحسين الذاتي — v3.9

- **الملفات**: `.opencode/agent/deep-agent.md` · الأمر `/deep-improve` ·
  محرك القياس `scripts/deep_audit.py` · السجل `docs/DEEP-BACKLOG.md`
  · التقارير `output/deep-audit/report-*.md`
- **الفكرة**: وكيل يحلل أداء الأداة بالبيانات (6 فحوص: حراس، جرد،
  مكتبة، دروس، وحدة الموديل، بوابة Remotion) ثم يحسّن **عنصراً واحداً
  لكل دورة** — بأصغر تغيير محروس بـ brand_check + validate قبل/بعد
  والتراجع الفوري عند الكسر.
- **النطاق الأربع**: منتجات الموشن غرافيك (U2)، بنّاءو 3D (U1)، أصول
  المكتبة (U7)، وأداة المصحح العلمي (قائمة فحص scientific-reviewer
  تثري بكل نمط خطأ متكرر).

## أرقام الإصدار الثاني

| مقياس | القيمة |
|---|---|
| بنّاؤو 3D | **56** (v3.7: +10 جيولوجيا +5 أحياء متقدمة) |
| مكوّنات موشن غرافيك | **25** (v2.2/v3.7: +6 جيولوجيا ووراثة) |
| قوالب Manim | 5 (v3.7: +tectonic_scene) |
| وكلاء OpenCode | **13** (v3.9: +deep-agent، academic-reference) — موديل موحّد واحد |
| أوامر | **17** (v3.9: +/deep-improve، /academic-reference، /scan-textbook) |
| مخططات JSON | **8** (v3.9: +reference.schema.json) |
| صور الكتب المدرسية (U9/U11) | 482 في 15 فصلاً — والبنية manuel/<niveau>/<matiere>/ |

أرقام الإصدار الثاني الأصلية (للمراجع التاريخية):

| المقياس | القيمة (v2) |
|---|---|
| وكلاء OpenCode | 11 (3 جدد: voice-engineer، mastering-engineer، social-exporter) |
| أوامر | 14 (5 جديدة: /voice، /master، /export-social، /library، /save-asset) |
| مخططات JSON | 7 (voice + mastering + social-export + asset.manifest جدد) |
| نماذج 3D بارامترية | 30 (+14 في v2.5: مناعة/بيولوجيا جزيئية/بلاستيدة/انقسام اختزالي/تبادلات غازية) |
| أصول محفوظة U7 | 21 (1 validated + 20 review — 16 منها جدد v2.5) تغطي 34 فيديو عبر reuseFor |
| مكوّنات موشن غرافيك | 18 (5 جديدة) |
| مراحل خط الإنتاج | 10 (0→9) + بوابات بشرية أربع |
| ملفات pipelines | 9 (07-voice، 08-mastering، 09-social-export جدد) |
