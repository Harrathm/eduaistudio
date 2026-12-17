# S10 — Quiz : le réflexe passe-t-il par le cerveau ?

| الحقل | القيمة |
|---|---|
| النوع | quiz |
| المحرك | remotion (Remotion 2D) |
| الفصل | — (مراجعة بين C4 والملخص) |
| لغة الدرس | fr — الاتجاه LTR |
| المدة | 25.5 ث (765 إطاراً @30fps) |
| الانتقال | fade داخل / fade خارج |
| التركيبة | `S10_quiz` |

## ما يعرضه المشهد

سؤال استرجاع فعّال حول **الخطأ الشائع** `misconceptions[0]` في lesson.json
(«المنعكس يصعد إلى الدماغ ثم ينزل»). أربعة خيارات A/B/C/D، وكشف الجواب عند
الإطار **360** (12 ث): الخيار الصحيح يضيء أخضر مع أيقونة صح، والباقي يخفت،
ثم رقاقتان تشرحان التعليل باختصار.

## التسلسل الزمني

| الإطار | الحدث |
|---|---|
| 0–4 | أيقونة + عنوان `Quiz éclair` |
| 40 | ظهور السؤال ثم الخيارات بتتابع |
| **360** | الكشف: `Faux — le trajet est spinal, direct` يضيء، البقية تخفت |
| 380 | `CalloutBadge` success: `Faux : la moelle commande directement le muscle` |
| 560 | `CalloutBadge` info: `Aucun relais cérébral : réflexe involontaire` |
| 721 | fade out |

## النص على الشاشة

- السؤال: `Vrai ou faux : le réflexe remonte au cerveau ?`
- الخيارات:
  - A `Vrai — il monte puis redescend`
  - B `Faux — le trajet est spinal, direct` ✅
  - C `Vrai — mais le cerveau ne décide pas`
  - D `Faux — le message ne quitte pas le muscle`
- التعليل: `Faux : la moelle commande directement le muscle` / `Aucun relais cérébral : réflexe involontaire`

## نقاط المراجعة العلمية

1. الجواب الصحيح = **Faux** (الخيار B)، لأن مركز المنعكس هو النخاع الشوكي
   والمسار مباشر (F01 + `misconceptions[0].correct`).
2. الخياران A و C يمثّلان المغالطة نفسها بصيغتين — لا يُقبل أي منهما.
3. الخيار D خطأ تشريحي (الرسالة تصل العضلة عبر الوصل العصبي العضلي).
4. المدة الكافية للتأمل قبل الكشف: 12 ثانية.

## المراجعة البصرية

- [ ] الخيار الصحيح فقط هو المضيء عند الإطار 360.
- [ ] الحروف لاتينية `A/B/C/D` (لا حروف عربية) وشارة السؤال `?`.
- [ ] السؤال والخيارات محاذاة يسارية LTR.
- [ ] الرقاقتان لا تتجاوزان حافة الإطار.

## ملاحظة على المكوّنات المشتركة

أُضيفت إلى `QuizCard` ثلاث خصائص اختيارية بقيم افتراضية تحفظ السلوك العربي:
`dir` (افتراضي `rtl`)، `letters` (افتراضي «أ ب ج د»)، `badge` (افتراضي «؟»).
