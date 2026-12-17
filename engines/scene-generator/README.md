# Scene Generator — مولد المشاهد (v2 / Unit 4)

> **الوحدة 4 من الإصدار الثاني**: كل فقرة من السيناريو المعتمد تتحول إلى مشهد
> مستقل له مجلده وبياناته وأوامره — مع التحكم الكامل في مدته وحركاته وعناصره.

## ماذا يولّد؟

لكل مشهد في `storyboard.json` (بعد موافقة المستخدم):

```
output/<slug>/scenes/S06-process/
├── scene.json     بيانات مطابقة للمخطط: المدة، الإطارات، أوامر المعاينة
│                  والتصدير الجاهزة، المكوّنات والأيقونات من الستوري بورد
├── preview.md     بطاقة المشهد: وصف بصري، حركة، نص شاشة، صوت، قائمة تحقق
└── scene.py       (manim/blender) هيكل كود مستورد للثيم + TODO موجّه

مشاهد Remotion → engines/remotion2d/src/scenes/<slug>/Sxx_type.tsx
                 + تسجيل تلقائي في السجل المركزي index.ts
```

## كيف يتحكم في المدة والحركات والعناصر؟

| البعد | المصدر في storyboard.json | أثره في المشهد المولد |
|---|---|---|
| المدة | `duration` + `voiceover.words` | `durationSeconds` و`durationFrames` وأمر التصدير كامل الأزمنة |
| الحركات | `animationNotes` + `transitions.in/out` | TODO موجّه للوكيل + ربط TransitionStack |
| العناصر | `assets[]` (type: component/icon) | استيرادات TSX فعلية + صفوف أيقونات جاهزة |
| المحرك | `engine` | قالب الكود المناسب + أوامر manim/blender/remotion الصحيحة |

## التشغيل

```bash
# من جذر المشروع — بعد موافقة المستخدم على الستوري بورد
python engines/scene-generator/generate.py output/<slug>

# مشاهد محددة فقط (إعادة توليد بعد تعديل الستوري بورد)
python engines/scene-generator/generate.py output/<slug> --only S06,S07 --force

# عرض الخطة دون كتابة أي ملف
python engines/scene-generator/generate.py output/<slug> --dry-run
```

## البوابات والقواعد

1. يرفض العمل إن وُجد مشهد واحد `reviewStatus != approved` — الموافقة البشرية
   شرط لا تتجاوزه الأتمتة (سياسة semi-automation).
2. لا يستبدل مجلداً موجوداً إلا بعلم `--force`.
3. الكود المولد **سقالة توجيهية** وليس المنتج النهائي: تعبئتها الإبداعية
   مسؤولية الوكيل المختص عبر `/build-scene` — المولد اختصر القرارات الروتينية
   (المسارات، الأوامر، الاستيرادات، المدد).
4. بعد التوليد: `python scripts/validate.py --all` يجب أن ينجح.

## علاقته بالوحدات الأخرى

- يستهلك `storyboard.json` (الوحدة 2 سابقاً في v1) وأصول مكتبة v2 (مكوّنات
  الوحدة 2 + نماذج الوحدة 1).
- نواتجه هي مدخلات `/build-scene` و`/render`، و`voice/sync.json` (الوحدة 3)
  تُستهلك داخل تركيبات Remotion المولدة (KineticText).
