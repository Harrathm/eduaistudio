# Pipeline 10 — المرجع الأكاديمي (Unit 10: Academic Reference)

> **المدخل**: `lesson.json` صالح (+ `brief.json`) · درس اكتمل تحليله
> **المخرجات**: `reference.json` + `social/reference/<slug>_reference_<lang>.pdf`
> **الوكيل**: academic-reference | **الأمر**: `/academic-reference`

## الخطوات

| # | الخطوة | الأداة | بوابة |
|---|---|---|---|
| 1 | تحديد الدرس ولغة المرجع (لغة الدرس افتراضياً) | director | — |
| 2 | تحرير `reference.json` من lesson.json حصراً | وكيل academic-reference | — |
| 3 | التحقق من المخطط والدلالة | `validate.py reference.json` | آلية |
| 4 | استعراض المحتوى على المستخدم (مصطلحات/حقائق/مراجع) | director | **بشرية أول نسخة** |
| 5 | توليد PDF بهوية charte 2026 | `engines/reference-export/export.py` | — |
| 6 | فحص بصري (عنوان/اتجاه/اقتصاص) | وكيل academic-reference (رؤية) | — |
| 7 | تسجيل الناتج في بيانات النشر `social/` | metadata | مراجعة بيانات النشر |

## قواعد التحرير (لا استثناء)

1. **لا حقيقة بلا مصدر**: كل رقم في keyFacts له source نصي كامل من
   lesson.json → facts أو مرجع قائم. حقيقة بلا مصدر تحذف ولا «تقدّر».
2. **المراجع https حصراً** وعددها ≥ 2: الكتاب المدرسي أولاً ثم مرجع
   جامعي مفتوح (OpenStax) — لا موسوعات قابلة للتحرير.
3. **3-8 مصطلحات و3-10 حقائق كحد أقصى** — المرجع مختصر للقراءة بعد
   الفيديو لا كتاب بديل.
4. **لغة المرجع = لغة الدرس** (مصطلح فرنسي بين قوسين عند أول ورود
   في العربي — قاعدة §7).
5. الحالة الافتراضية `draft` — `reviewed` لا توضع إلا بقرار موثق من
   scientific-reviewer قبل النشر.

## خريطة الأوامر

```bash
python scripts/validate.py output/<slug>/reference.json
python engines/reference-export/export.py output/<slug>
# مثال جاهز في القالب:
python engines/reference-export/export.py examples/fonction-reproductrice-homme
```

## النشر على صفحة EDUAI Learning (فيسبوك)

- يُرفق الـPDF مع منشور الفيديو (مرفق مستند) — لا رفع آلي (سياسة
  النشر §1 في pipelines/09).
- سطر التعريف المقترح في المنشور: «المرجع الأكاديمي للدرس — المصطلحات
  والأرقام بمراجعها» ثم 3 وسوم من بيانات النشر.
- أوقات الذروة للنشر: كما في pipelines/09 §سياسة النشر.
