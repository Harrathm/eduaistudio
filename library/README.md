# مكتبة الأصول المحفوظة — Anatomical Asset Library (U7)

> **الوحدة 7 من الإصدار الثاني**. الفرق بين هذه المكتبة ومكتبتي المحركات:
> U1/U2 مكتبتا **كود** (بنّاؤون بارامتريون ومكوّنات)، أما U7 فهي مخزن
> **أصول مُحقَّقة علمياً** حُصدت من دروس منجَزة — كل أصل هنا بنى مرة واحدة،
> راجَعه `scientific-reviewer`، ثم يُستهلك في أي فيديو قادم دون إعادة بناء.

## لماذا U7؟ (الميزة التراكمية)

بدون مكتبة أصول: كل فيديو جديد يعيد بناء الخصية والبربخ والمسار من الصفر
— نفس الكلفة في كل مرة. مع U7: الدرس الأول ينتج 5 أصول، والخمسة دروس
التالية (بنية الخصية، تنظيم الأنبوب المنوي، التكوين النطفي، مسار النطائف،
الوظيفة الإفرازية للخصية) تستهلكها جاهزة — الكلفة تتراجع والاتساق البصري
والعلمي يتراكم. **هذا هو الأصل الاستراتيجي للاستوديو.**

## بنية المخزن

```
library/
├── README.md                        ← هذا الملف (الميثاق)
├── INDEX.json                       ← فهرس مولّد آلياً — لا يُعدل يدوياً
├── schemas/
│   └── asset.manifest.schema.json   ← مخطط asset.json
├── svt/<مجال>/<جهاز أو موضوع>/<أصل>/
│   ├── asset.json                   ← المانيفست: هوية + بنّاء + مصادر + مراجعة
│   ├── build.py                     ← أصول Blender: يستدعي بنّاء U1 جاهزاً
│   ├── *.svg / *.tsx                ← أصول Remotion: جاهزة مباشرة
│   ├── <organe>.blend               ← ناتج البناء (يُنشأ أول تنفيذ)
│   └── preview.png                  ← معاينة ثابتة للمراجعة
└── manuel/<المستوى>/<المادة>/<فصل>/   ← بنك صور الكتب المدرسية (U9/U11)
    └── (نفس بنية الأصل: asset.json + images.json + build.py + images/)
```

> **v3.9**: أصول الكتب المدرسية تُنظّم حسب المستوى والمادة —
> `library/manuel/4eme-sciences-experimentales/svt/…` — ويضيفها ماسح
> الكتب (U11: `engines/textbook-scanner/`) عبر بوابة وصف كاملة.

## الفصول المغطاة (43 أصلاً — v2.6: 21 في v2.5 + 22 من حزمة المنهاج)

| الفصل | المسار | الأصول | مصدر التوسعة |
|---|---|---|---|
| reproduction-humaine | `svt/humain/appareil-reproducteur-masculin/` | 5 (4×3D + مخطط) | v2.1 |
| reponse-immunitaire | `svt/humain/systeme-immunitaire/` | 9 (8×3D + مخطط عام) | **v2.5** |
| genetique-moleculaire | `svt/biologie-cellulaire/` (adn, synthese + مخطط) | 3 | **v2.5** |
| activite-enzymatique | `svt/biologie-cellulaire/action-enzymatique/` | 1 | **v2.5** |
| brassage-genetique | `svt/biologie-cellulaire/meiose/` | 1 | **v2.5** |
| photosynthese | `svt/biologie-vegetale/chloroplaste/` | 1 | **v2.5** |
| respiration | `svt/humain/systeme-respiratoire/echange-gazeux-alveolaire/` | 1 | **v2.5** |

> الأصول الـ16 الجديدة في v2.5 دخلت مباشرة بحالة `review/pending` — تبني
> الموديل بـ build.py ثم تعرض المعاينة على `scientific-reviewer` قبل أي
> ترقية إلى `validated` (نفس بوابة الحصاد الأصلية).

## دورة حياة الأصل (الحصاد)

```
مشهد مُتحقَّق في درس منجز
        │
        ▼
/save-asset ──→ مجلد أصل + asset.json + build.py + المصادر
        │
        ▼
blender --background --python build.py -- --preview   (بناء + معاينة)
        │
        ▼
بوابة بشرية: scientific-reviewer يراجع المعاينة والمصادر
        │  مقبول: status=validated + review.approved
        ▼
python scripts/library.py validate && python scripts/library.py index
        │
        ▼
الأصل جاهز — يظهر في INDEX.json وتستهلكه الدروس القادمة
```

## القواعد الملزمة

1. **ابحث قبل أن تبنِ**: قبل أي عضو/مخطط جديد → `python scripts/library.py list`
   ثم فهرسا U1/U2. الجاهز المُحقَّق يُستهلك كما هو أو بمعايرة (`params`) فقط.
2. **لا يُعدَّل أصل `validated`** إلا بإصدار جديد (SemVer) مع سطر مراجعة جديد.
3. **كل أصل يحمل مصادره**: OpenStax أو الكتاب المدرسي التونسي — أصل بلا مصدر
   لا يخرج من `draft` أبداً.
4. **أصول Blender لا تحمل نصوصاً** — التسميات طبقة Remotion فوق المقطع
   (نفس قواعد U1). أصل SVG يحمل تسمياته بالعربية RTL والمصطلح الفرنسي.
5. **البناء قابل للتكرار**: بذرة ثابتة داخل البنّاء — نفس الأصل نفس النتيجة.
6. `INDEX.json` مولّد حصراً بـ `python scripts/library.py index` — لا تحرير يدوي.

## الاستهلاك في درس جديد

```bash
# 1) اعرض ما هو جاهز (الفلاتر: --type / --engine / --status / --tag / --level / --domain)
python scripts/library.py list
python scripts/library.py list --tag immunite-innee
python scripts/library.py list --level 4eme-sciences-experimentales
python scripts/library.py list --domain manuel --type reference-image
python scripts/library.py info svt-immunite-phagocytose

# 2) انسخ الأصل المطلوب إلى الدرس
python scripts/library.py export svt-humain-testicule --to output/<slug>/assets

# 3) أصول Blender: ابنِ الموديل داخل الدرس إن احتجت مقاييس جديدة
blender --background --python output/<slug>/assets/testicule/build.py -- --preview

# أصل SVG (Remotion): يُستورد مباشرة في مشهد Remotion عبر staticFile()
# ثم تُضاف التسميات التفاعلية بمكوّنات U2 (DiagramLabel + SmartArrow)
```

## Quickstart (français)

```powershell
python scripts\library.py validate          # valider tous les manifestes
python scripts\library.py list              # lister les actifs validés
python scripts\library.py stats             # comptages par type/statut
python scripts\library.py index             # régénérer INDEX.json
python scripts\library.py export svt-humain-epididyme --to output\<slug>\assets
blender --background --python library\svt\humain\appareil-reproducteur-masculin\epididyme\build.py -- --preview
```

Après chaque leçon terminée : `/save-asset` pour récolter les actifs
réutilisables (règle : récolter ≥ 2 réutilisations prévisibles ou sur
demande explicite). L'actif passe par la porte humaine de validation
scientifique avant `status=validated`.

## Références techniques

- OpenStax — *Anatomy and Physiology 2e*, §27.1 « Testicular Reproductive System »
- OpenStax — *Biology 2e*, §43.3 « Human Reproductive Anatomy and Gametogenesis »
- Remotion — « Render your video » : https://www.remotion.dev/docs/render
- Remotion — « Composition » : https://www.remotion.dev/docs/composition

### v2.6 — حزمة المنهاج (22 أصلاً جديداً)

- **الجهاز التناسلي الأنثوي**: vue-appareil-feminin · ovaire-coupe ·
  follicule-de-graaf (3D) + cycle-sexuel-feminin (مخطط منحنيات هرمونية)
- **الولادة**: fecondation (3D بأربع وضعيات) · premiers-stades-embryon
  (3D بخمسة أطوار) + contraception-methodes · procreation-medicale (مخططان)
- **الوراثة**: caryotype (3D بـ--sex) + brassage-genetique ·
  arbre-genealogique (مخططان)
- **التطور**: arbre-phylogenetique (مخطط الشجرة والتماثلات)
- **الفيزيولوجيا العصبية**: neurone · synapse · jonction-neuromusculaire ·
  sarcomere · arc-reflexe-myotatique (3D) + potentiel-action (chart)
- **القلب والأوعية**: regulation-pression-arterielle (مخطط المنعكس الضاغط)
- **المناعة (استكمال)**: marqueurs-soi-cmh (3D) + reponse-immunitaire-deux-voies
  · cycle-vih (مخططان)

كلها بمصادر مزدوجة: الكتاب المدرسي (في notes) + فصول OpenStax مُتحقَّق
من روابطها (في sources) — وترتبط بالفصول المقابلة عبر
`library/curriculum/` (انظر `scripts/curriculum.py coverage`).
