# S07 — Ganglion spinal / corne dorsale (comparaison anatomique)

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion (Remotion 2D) |
| الفصل | Le centre : la moelle épinière (C3) |
| لغة الدرس | fr — الاتجاه LTR |
| المدة | 40.0 ث (1200 إطاراً @30fps) |
| الانتقال | fade داخل / fade خارج (TransitionStack) |
| التركيبة | `S07_concept` |

## ما يعرضه المشهد

مقارنة بصرية مباشرة بين بنيتين كثيراً ما تُخلطان: **الغليون الجذري الظهري**
(ganglion spinal — خارج النخاع، أجسام الخلايا الحسية) و**القرن الظهري**
(corne dorsale — داخل المادة الرمادية للنخاع، مستقبِل الرسالة الحسية)، مع
تصحيح صريح للمغالطة عبر رقاقة تحذير، ثم شريط تعريفي يجمع الخلاصة.

## التسلسل الزمني (بالإطارات)

| الإطار | الحدث |
|---|---|
| 4 | عنوان `Ganglion dorsal ≠ corne dorsale` + سطر فرعي |
| 120 | `ComparisonSplit` (dir=ltr): الغليون يساراً، القرن الظهري يميناً، شارة `≠` في المنتصف |
| 470 | `SmartArrow` يمين: « Arrivée sensitive » (أخضر biology) |
| 600 | `SmartArrow` يسار متقطع: « Départ moteur » (برتقالي anatomy) |
| 700 | `CalloutBadge` warning: « Ganglion hors moelle, corne dans la moelle » |
| 940 | `LowerThird`: « Deux niveaux, un seul trajet » |
| 1156 | بداية الـ fade out |

## النص على الشاشة

- العنوان: `Ganglion dorsal ≠ corne dorsale`
- الفرعي: `Deux structures voisines, deux positions distinctes`
- نقاط الغليون: `Corps cellulaires des neurones sensitifs` / `Hors de la moelle épinière` / `Sur la racine dorsale`
- نقاط القرن: `Substance grise interne` / `Reçoit le message sensitif` / `À l'intérieur de la moelle`
- تحذير: `Ganglion hors moelle, corne dans la moelle`
- الأسهم: `Arrivée sensitive` / `Départ moteur`

كل نص فرنسي (LTR)، لا نص عربي، وكل عنصر ≤ 12 كلمة.

## نقاط المراجعة العلمية

1. الغليون **خارج** النخاع ويحوي أجسام الخلايا الحسية — مطابق لـ lesson.json
   (`misconceptions[1]`) و`sections[2]`.
2. القرن الظهري **داخل** المادة الرمادية ويستقبل الرسالة الحسية — لا خلط بين
   «racine dorsale» و«corne dorsale» في النص.
3. السهم المتقطع يمثّل **خروج** الأمر المحرّك من القرن البطني (اتجاه اليسار =
   عودة نحو الطرف)؛ السهم الأخضر يمثّل **وصول** الرسالة الحسية (اتجاه اليمين).
   الأسهم دلالية لا كمية.
4. لا تُعرض أي أرقام أو مسافات قياسية في هذا المشهد.

## المراجعة البصرية

- [ ] اتجاه LTR ومحاذاة يسارية؛ عنوان الغليون في اللوحة اليسرى (يُقرأ أولاً).
- [ ] شارة `≠` لا تحجب نص النقاط.
- [ ] `CalloutBadge` أسفل اليسار و`LowerThird` أسفل اليمين — لا تراكب.
- [ ] الأيقونتان `cell` و`layers` ظاهرتان (ليستا مربعات فارغة).
- [ ] تباين النص ≥ 4.5:1.

## ملاحظة على المكوّنات المشتركة

أُضيف إلى `ComparisonSplit` خاصية اختيارية `dir?: "rtl" | "ltr"` (افتراضياً
`rtl` — سلوك المشاهد العربية القديمة لم يتغيّر)، لأن المكوّن كان يفرض RTL
داخلياً. هذا امتداد props وليس مكوّناً جديداً.
