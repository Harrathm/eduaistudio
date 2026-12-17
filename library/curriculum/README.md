# مكتبة المنهاج — U8 Curriculum Library (v2.6)

> **تحويل الكتاب المدرسي إلى عناصر قابلة لإعادة الاستخدام.** كل فصل من
> فصول SVT الرابعة علوم تجريبية (CNP تونس 2010) أصبح ملف JSON جاهزاً
> يغذّي خط إنتاج الفيديو مباشرة: أهداف، أسئلة، مفردات عربية-فرنسية،
> مفاهيم بتجسيد بصري، حقائق موثقة، خطة مشاهد بالأصول الجاهزة، وتمارين
> باك مع التصحيح.

## البنية

```
library/curriculum/
├── programme-4scs.json     ← خريطة البرنامج (5 محاور × 15 فصلاً) والإحصائيات
└── chapters/
    ├── t1-c1-fonction-reproductrice-homme.json
    ├── t1-c2-... (3 فصول المحور الأول)
    ├── t2-c1-brassage... / t2-c2-... (فصلا الوراثة)
    ├── t3-evolution-biologique.json (المحور الثالث فصل وحيد)
    ├── t4-c1 ... t4-c5 (5 فصول الفيزيولوجيا العصبية)
    └── t5-c1 ... t5-c4 (4 فصول المناعة)
```

## الاستعمال من قناة الإنتاج

```bash
# استكشاف البرنامج
python scripts/curriculum.py list
python scripts/curriculum.py info t5-c3-deroulement-reponse-immunitaire

# تصدير فصل إلى مساحة عمل درس (lesson.json جاهزة للمرحلة التالية)
python scripts/curriculum.py export t5-c3-deroulement-reponse-immunitaire --to output/lecon-reponse/

# تغطية الأصول عبر الفصول كلها
python scripts/curriculum.py coverage
```

ملف الفصل يحوي `scenePlan` حيث كل مشهد يشير بمعرّفات إلى أصول مخزن U7
(`assets.recommended`) — نفس المعرّفات في `library/INDEX.json`، فلا حاجة
لبناء أي شيء من الصفر عند إنتاج أي فيديو من فيديوهات الكتاب الـ15.

## المخاطرة العلمية

- كل ملف يحمل `facts` موثقة المصدر (الكتاب المدرسي CNP 2010) مع درجة ثقة.
- الأصول المرجعية مستندها مزدوج: الكتاب المدرسي (ملاحظات manifest) + فصول
  OpenStax مُتحقَّق من روابطها (في `sources`).
- الفصول بانتظار بوابة المراجعة العلمية كأصول U7 (status: review).

## العلاقة مع الوحدات الأخرى

| الوحدة | العلاقة |
|---|---|
| U1 (مكتبة 3D) | scenePlan يستدعي بنّائها عبر أصول U7 |
| U7 (مخزن الأصول) | `assets.recommended` = معرّفات asset.json |
| U3/U4 (صوت ومشاهد) | ملف الفصل يُصدَّر كـ lesson.json فيبدأ خط الإنتاج |
| قالب lesson-brief | الحقول نفسها تملأ تلقائياً بدل يدوياً |
