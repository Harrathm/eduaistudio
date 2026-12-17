# مكتبة 3D العلمية — Scientific 3D Engine (v2)

> **الوحدة 1 من الإصدار الثاني** (56 بنّاءً منذ v3.7: +10 جيولوجيا +5 أحياء متقدمة). بنّاؤون بارامتريون في
> Blender 4.x يعملون headless بالكامل — لا ملفات `.blend` ولا موديلات خارجية.

## لماذا مكتبة؟

في v1 كان كل مشهد 3D يبني هندسته من الصفر داخل قالب `organ_3d.py` / `cell_3d.py`.
في v2 تُبنى الهندسة مرة واحدة في **بنّاء قابل للمعايرة**، ويستدعيه أي مشهد
من أي درس بسطر واحد — نفس فلسفة مكوّنات Remotion مطبقة على 3D.

## الفهرس

| البنّاء | الوحدة | الدرس النموذجي | ملاحظات |
|---|---|---|---|
| `build_testis(with_cross_section, scale)` | `organs.py` | الوظيفة التناسلية الرجالية | مقطع عرضي + 7 أنابيب منوية متوهجة |
| `build_kidney(scale)` | `organs.py` | الإطراح (الكلية) | قشرة + حوض زجاجي + هرم |
| `build_uterus(scale)` | `organs.py` | الوظيفة التناسلية عند المرأة | قرنان + مبيضان متوهجان |
| `build_heart_chambers(scale)` | `organs.py` | الدورة الدموية | بطينان عضليان + أذينان دمويان |
| `build_brain_lobes(scale)` | `organs.py` | الجهاز العصبي | 6 فصوص بألوان نطاقات مستقلة |
| `build_epididymis(scale)` | `organs.py` | نضج النطائف / مسارها | قناة حلزونية (16 لفة) + رأس وذيل |
| `build_spermatic_pathway(scale)` | `organs.py` | مسار النطائف | أسهر متعرج + أمبولة + نقطتا مرجع مضيئتان |
| `build_accessory_glands(scale)` | `organs.py` | الغدد الملحقة | بروستات + إحليل زجاجي + حويصلتان + غددتا كاوبِر |
| `build_spermatozoon(scale, segments)` | `cells.py` | النطائف | رأس + أكروزوم + قطعة وسطى + سوط مقسم للحركة الموجية |
| `build_ovum(scale)` | `cells.py` | الإلقاح | منطقة شفافة + 16 خلية تاجية |
| `build_somatic_cell(scale, organelles)` | `cells.py` | أي درس خلوي | نواة متوهجة + متقدرات + غولجي |
| `build_neuron(scale)` | `cells.py` | التواصل العصبي | تغصنات + محور بغمد مياليني مقسم |
| `build_epithelium_tissue(rows, cols, scale)` | `cells.py` | الأنسجة | خلايا سداسية على صفيحة قاعدية |
| `build_chloroplast(scale, grana_count)` | `cells.py` | التصنيع الضوئي **(v2.5)** | جرانا بأقراص متوهجة + صفيحات + نشا + DNA حلقي |
| `build_hormonal_axis(scale, particles)` | `phenomena.py` | التنظيم الهرموني | 3 عقد + مجارٍ + **دالة تحريك الجسيمات** (إصلاح v2.5 لمفاتيح الربط) |
| `build_mitosis_stage(stage, scale)` | `phenomena.py` | الانقسام المتساوي | prophase/metaphase/anaphase/telophase |
| `build_meiosis_stage(stage, scale)` | `phenomena.py` | الانقسام الاختزالي **(v2.5)** | 7 مراحل: تصالب وقطعة معاد تدويرها في prophase-1 |
| `build_alveolus_exchange(scale, particles)` | `phenomena.py` | التبادلات الغازية **(v2.5)** | حويصلات + شعرة دموية + جسيمات O2/CO2 بعبور دوري |
| `build_diffusion(particles, scale)` | `phenomena.py` | الانتشار | غشاء بمسام + **دالة توزيع زمنية** |
| `build_antibody(scale)` | `immunity.py` | الأجسام المضادة **(v2.5)** | بنية IgG كاملة: Y + سلسلتان خفيفتان + موقعا ارتباط متوهجان |
| `build_lymphocyte_t(scale, tcr_count)` | `immunity.py` | المناعة الخلوية **(v2.5)** | مستقبلات TCR + محددات CD — جسم أزرق ثلجي |
| `build_lymphocyte_b(scale, bcr_count)` | `immunity.py` | المناعة الخلطية **(v2.5)** | BCR على هيئة Y مصغّر + MHC-II — جسم أخضر |
| `build_macrophage(scale)` | `immunity.py` | المناعة الطبيعية **(v2.5)** | كتلة أميبية + أقدام كاذبة + حويصلات هضمية |
| `build_virus(scale, spike_count)` | `immunity.py` | VIH/الفيروسات **(v2.5)** | قفيصة داخل غلاف + أشواك HA/NA + قطع ARN |
| `build_bacterium(scale, detail)` | `immunity.py` | البكتيريا والممرضات **(v2.5)** | نيوكليويد + بلازميدات + سياط — detail=full/lite |
| `build_phagocytosis_scene(scale, stage)` | `immunity.py` | البلعمة **(v2.5)** | 4 وضعيات approach→digest + **animate_engulf(t)** |
| `build_lymph_node(scale)` | `immunity.py` | الجهاز اللمفي **(v2.5)** | محفظة + جريبات متوهجة + نخاع + أوعية واردة/صادرة |
| `build_dna_helix(scale, base_pairs, turns)` | `molecular.py` | بنية ADN **(v2.5)** | A=T كهرماني وG≡C أخضر + **animate_rotate(t)** بلا parenting |
| `build_protein_synthesis(scale, codons)` | `molecular.py` | الترجمة **(v2.5)** | ريبوسوم + ARNm ملون + ARNt (AUG/UAC) + **animate_translocate(t)** |
| `build_enzyme_reaction(stage, scale)` | `molecular.py` | الفعل الأنزيمي **(v2.5)** | مفتاح/قفل بثلاث حالات + **animate_reaction(t)** |

| `build_female_tract(scale)` | `reproduction.py` | الوظيفة التناسلية عند المرأة **(v2.6)** | رحم + بوقان مهدبان + مبيضان + مهبل + مثانة للسياق |
| `build_ovary_section(scale)` | `reproduction.py` | التكوّن الجريبي **(v2.6)** | قشرة ولب + 5 أطوار جريبية + جسم أصفر متوهج |
| `build_follicle_mature(scale)` | `reproduction.py` | جريب دي غراف **(v2.6)** | أغلفة متتالية + جوف + تلة بيضية + منطقة شفافة (مطابق للمخطط 5ب) |
| `build_fertilization(scale, stage)` | `reproduction.py` | الإلقاح **(v2.6)** | 4 وضعيات approach→cortical + **animate_fertilize(t)** |
| `build_early_embryo(scale, stage)` | `reproduction.py` | الأطوار الجنينية الأولى **(v2.6)** | zygote/2/4/توتية/كيسة أريمية — نواوان مشيجيان بلونين |
| `build_synapse(scale, stage)` | `neuro.py` | المشبك **(v2.6)** | 4 حالات resting→binding — حويصلات وشق ومستقبلات تتوهج |
| `build_neuromuscular_junction(scale)` | `neuro.py` | المفصل العصبي-العضلي **(v2.6)** | بصلات متفرعة + ACh + أثنات تحت عصبية |
| `build_sarcomere(scale, stage)` | `neuro.py` | القسيم العضلي **(v2.6)** | rest/contracted + **animate_contract(t)** — انزلاق الأكتين/الميوسين |
| `build_spinal_reflex_arc(scale)` | `neuro.py` | المنعكس العضلي **(v2.6)** | نخاع بفراشة رمادية + مسار حسي سماوي ومحرك كهرماني ومشبك مركزي |
| `build_karyotype(scale, sex, show_homing)` | `genetics.py` | الوراثة البشرية **(v2.6)** | 23 زوجاً بصفّين --sex xy/xx + تلوين أبوي/أمي للطرز |
| `build_mhc_marker(scale, kind)` | `immunity.py` | الذات واللاذات **(v2.6)** | kind=self/apc: CMH-I بببتيد ذاتي مقابل CMH-II بببتيد غريب |

## الفهرس — الجيولوجيا (v3.7) · `geology.py`

| البنّاء | الدرس النموذجي | ملاحظات |
|---|---|---|
| `build_earth_cutaway(scale, detail)` | بنية الأرض الداخلية | أربع كرات بربع مقتطع + قصابات معدنية + **animate_rotate(t)** |
| `build_volcano(scale, stage, detail)` | البراكين | مقطع ربعي يكشف الغرفة والقناة؛ dormant/active/erupting + قبة حمة ودخان |
| `build_plate_boundary(kind, scale)` | تكتونية الصفائح | divergent/convergent/transform + **animate_drift(t)** لكل نمط |
| `build_fold_structure(kind, scale, layers)` | الطيات | محدب/محدب بشرائح قوسية متناوبة الألوان (3-7 طبقات) |
| `build_fault_structure(kind, scale, slip)` | التصدعات | طبيعي/عكسي بإزاحة قابلة للمعايرة + مؤشرا نزوح |
| `build_strata_column(scale, layers, tilt_deg, unconformity)` | العمود الطبقي | أعمار جانبية + سطح عدم توافق اختياري + ميل |
| `build_crystal_lattice(kind, scale, cells, detail)` | البلورات والمعادن | nacl / cubic / graphite — أيونان متناوبان بروابط موجهة آلياً |
| `build_fossil(kind, scale, detail)` | الأحافير | أمونيت على لولب ذهبي / ثلاثي فصوص مفصص داخل المصدر الصخري |
| `build_rock_specimen(kind, scale, detail)` | أنواع الصخور | كتلة مشوهة حتمياً: نارية ببلورات / رسوبية بتصفيح / تحولية بتعريق |
| `build_seismic_waves(scale, waves, detail)` | الزلازل | حلقات تتمدد من البؤرة + مبنى يرتج + **animate_waves(t) / animate_shake(t)** |

## الفهرس — الأحياء المتقدمة (v3.7) · `bio_advanced.py`

| البنّاء | الدرس النموذجي | ملاحظات |
|---|---|---|
| `build_mitochondrion(scale, detail)` | التنفس الخلوي | غشاءان بلوريّان + أعراف متعرجة + ATP متوهج + **animate_matrix(t)** |
| `build_plasma_membrane(scale, transport, detail)` | أغشية وانتقالات | ثنائية فسفورية + قناة + كوليسترول؛ passive/active + **animate_transport(t)** |
| `build_dna_replication(scale, stage, detail)` | تضاعف الـ ADN | جراب بهيليكاز وخيطان ابنيان وقطع أوكازاكي (3 مراحل) |
| `build_transcription(scale, stage, detail)` | الاستنساخ | ARN بوليميراز يزحف وARNm يطول بقوس علوي (3 مراحل) |
| `build_ecosystem_diorama(scale, biome, detail)` | الأنظمة البيئية | مجسم temperate (بحيرة وأشجار مخروطية) أو arid (كثبان وصبّار) |

## الأداء (v3.7 — معاينة أسرع قراراً واحداً)

- **لوحات الجودة**: `render_settings(profile="draft|standard|final")` و`render_still(profile="draft")`
  تقرأ `engines/blender/render_profiles.json` — draft يرندر بربع الدقة و16 عينة
  (~5x أسرع) للتحقق البنيوي قبل الموافقة، وfinal للقطة النهائية وحدها.
- **detail="lite"**: البنّاؤون الثقيلون يقبلون `detail` — «lite» ينصّف الأجزاء
  للمعاينات دون مساس بالنسخة النهائية.
- **لوحة المعاينة الدفعة**: `blender --background --python
  library/preview_grid.py -- --profile draft` تولّد مصغّراً لكل بنّاء في
  `library/previews/` + `INDEX.json` — اختيار الأصل بالعين بدل بناء تجريبي لكل مرشح.

## مثال: مشهد المحور الهرموني (الدرس المرجعي)

```python
# scenes/S11-controle-hormonal/axis_3d.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(          # جذر engines/blender
    os.path.abspath(__file__)))))  # عدّل حسب عمق المجلد
from eduai_materials import set_world_background, setup_camera, setup_three_point_lighting
from library.phenomena import build_hormonal_axis

axis = build_hormonal_axis(scale=1.2, particle_count=12)
set_world_background()
cam, target = setup_camera(location=(0, -6.2, 1.6), target=(0, 0, 0), focal_length=55)
setup_three_point_lighting()

# التحريك: في حلقة الإطارات الرئيسية للمشهد
# axis["animate_particles"](frame / 30, speed=0.12)
```

## قواعد ملزمة (موروثة من v1 + موسعة)

1. **ناتج موحد**: كل بنّاء يعيد قاموساً فيه `objects` (اسم → كائن Blender)
   و`center`، وقد يضيف دوال تحريك `animate_*` جاهزة للاستدعاء كل إطار.
2. `random.seed` ثابت داخل كل بنّاء — رندر قابل للتكرار.
3. لا نصوص داخل 3D؛ التسميات طبقة Remotion (`DiagramLabel`) فوق المقطع.
4. المواد والإضاءة والكاميرا **حصراً** من `eduai_materials.py` — ممنوع
   إنشاء مادة داخل بنّاء بلون خام؛ استورد `THEME`.
5. المقياس `scale` بارامتر أول موضعي دائماً (الافتراضي 1.0 = عضو يشغل
   ~2 وحدة عالمية؛ الكاميرا توضع على بعد 4–7 وحدات).
6. قاعدة v1 باقية: **مشهد 3D واحد كحد أقصى لكل فيديو** (20–40 ث)، والباقي
   يستبدل بمخططات Manim/Remotion — ما لم يوافق المستخدم صراحة على أكثر.

## التكلفة والزمن المرجعي (EEVEE، 1080p، 30fps)

| النوع | أمثلة | زمن الرندر التقريبي* |
|---|---|---|
| عضو مفرد | testis, kidney | 2–5 د/ث فيديو |
| نسيج/خلية كثيفة | epithelium, somatic_cell | 4–8 د/ث |
| ظاهرة بجسيمات | hormonal_axis, diffusion | 6–12 د/ث |

*على معالج متوسط 6 أنوية — قياسك الفعلي يتفوق على أي تقدير.

## التوسعة

- بنّاء جديد → ملفه في `library/` تحت المجموعة المناسبة (`organs/cells/phenomena`)
  أو ملف جديد (`immunity.py` و`molecular.py` v2.5، `geology.py` و`bio_advanced.py` v3.7)
  لأجهزة وأنظمة كاملة — وأضفه إلى `REGISTRY` في `library/preview_grid.py`.
- حدّث هذا الفهرس وجدول `config/studio.properties.json → units.u1_scientific_3d.assetsCount`.
- أي بنّاء يستعمل مواد جديدة: أضف ألوانه إلى `THEME` أولاً (مثال v2.5: مفتاحا
  `immunity` و`pathogen`، ومثال v3.7: مفتاح `geology` #FFB347 داخل الشارة).
- **أصل محفوظ جاهز؟** راجع أولاً مخزن الأصول المُحقّقة U7 عبر
  `python scripts/library.py list` — إن وُجد أصل يفي بالغرض استُهلك كما هو،
  ولا يُبنى بنّاء جديد إلا لما لا تغطيه الأصول أو البنّاؤون.
