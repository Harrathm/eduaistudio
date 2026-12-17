# Unit 10 — محرك المرجع الأكاديمي (Reference Export)

> **U10 من v3.9** — يحوّل `output/<slug>/reference.json` إلى وثيقة PDF بهوية
> charte 2026 جاهزة للنشر مع الفيديو في صفحة **EDUAI Learning** على فيسبوك:
> شريط ترويسة كحلي باللوغو الأبيض + شارة مستوى برتقالية، ملخص أكاديمي،
> مصطلحات أساسية، لوحات أرقام موثقة المصدر، مرساة المنهاج، ومراجع مرقمة
> بروابطها — العربية RTL والفرنسية/الإنجليزية LTR.

## خط الإنتاج (من هو الوكيل؟)

هذا المحرك **ينفّذ ولا يؤلّف**: الوكيل `academic-reference` هو الذي يحرر
`reference.json` من lesson.json (لا حقيقة بلا مصدر)، ثم يستدعي المحرك:

```
/academic-reference <slug>
   └── وكيل academic-reference يكتب output/<slug>/reference.json  (مخطط schemas/reference.schema.json)
         └── python scripts/validate.py output/<slug>/reference.json   ← بوابة آلية
               └── python engines/reference-export/export.py output/<slug>
                     └── output/<slug>/social/reference/<slug>_reference_<lang>.pdf
```

مثال جاهز مرفق في القالب: `examples/fonction-reproductrice-homme/`
(reference.json + PDF مولد فعلياً في `social/reference/`).

## الاستعمال

```bash
# من جذر الاستوديو — اللغة من reference.json
python engines/reference-export/export.py output/<slug>

# تجاوز اللغة (مرجع فرنسي من درس عربي مثلاً)
python engines/reference-export/export.py output/<slug> --lang fr
```

## الاعتماديات

```bash
pip install -r engines/reference-export/requirements.txt
# reportlab + arabic-reshaper + python-bidi (+ pillow اختيارياً للوغو)
```

بلا هذه الحزم يرفض المحرك العمل برسالة واضحة (القاعدة: لا تنصب حزماً
داخل الوكلاء — AGENTS.md §13 — المستخدم يثبت بنفسه).

## ملاحظات تقنية مهمة (لمن يعدل المحرك)

1. **تشكيل العربية = قياس ثم bidi لكل سطر**: `wrap_text` يقيس الكلمات
   بالخطوط غير المشكّلة (أعرض قليلاً = لف أبكر = آمن)، والتشكيل يقع
   **مرة واحدة** عند الرسم في `draw_aligned → shape_if_arabic` — لا
   تشكّل النص مرتين أبداً (تشكيل مزدوج = حروف عرض مشوهة).
2. **اتجاه الأساس RTL مفروض**: `get_display(..., base_dir="R")` — بدونه
   تُقرأ الأسطر المبدوءة بصيغة لاتينية (2n=46…) بترتيب معكوس.
3. **سقوط أشكال العرض**: الخطوط الحديثة (Tajawal/Cairo) لا تحوي كل
   codepoints «أشكال العرض» القديمة (U+FB50–FEFF) التي ينتجها
   arabic_reshaper — المحرك يستبدل تلقائياً أي codepoint غير مغطى
   بحرفه الأساسي عبر التفكيك القياسي (الأحرف المتأثرة: ا د ذ و ة…
   شكلها المعزول مطابق لشكل السياق فلا يظهر فرق). الرموز المفقودة
   مثل → تُستبدل بـ «-».
4. **النص اللاتيني داخل مرجع عربي** (مراجع OpenStax، مرساة CNP، روابط):
   يلف ويُرسم LTR دائماً — bireader bidi على نص لاتيني كامل يكسره.
5. **اللوغو الرسمي يُقاس بالارتفاع** (logo-white.png شبه مربع 921×716) —
   القياس بالعرض كان يدفعه خارج الشريط الكحلي في الصفحات التالية.
6. **anti-slop v3.8**: أسطح مسطحة حصراً — لا تدرجات ولا ظلال ولا توهجات؛
   الفصل بين العناصر بالحدود (#2C4A6E) وشرطة القسم البرتقالية المسطحة.
7. **الروابط تنكمش لتناسب العرض** (حتى 6.3pt) — لا يُقص رابط أبداً.
8. عناوين الأقسام في `labels.json` منفصلة عن الكود عمداً (يبقى export.py
   ASCII خالصاً) — أضف لغة جديدة بإضافة مفتاح فيها.

## خرق متعمد واحد (موثق)

`level_txt` مكتوب «SVT - 4eme Sc. Exp. - Tunisie» بصيغة ASCII بدل
«4ème» — الترويسة تُرسم بخط Inter على مسار LTR ثابت، وتوحيد ASCII
يمنع أي انزياح bidi بين الأرقام والفرنسية.
