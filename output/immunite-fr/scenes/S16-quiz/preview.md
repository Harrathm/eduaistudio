# S16 — Quiz : la règle des transfusions

| الحقل | القيمة |
|---|---|
| النوع | quiz |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 22.0 ث (660 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
QuizCard avec la question et quatre options ; compte à rebours discret ; révélation de la bonne réponse avec explication animée et FormulaCard rappelant la règle ABO.

## ملاحظات الحركة
QuizCard options en stagger ; revealAt=540 (18 s) ; après révélation, CalloutBadge success avec la règle d'or ; question : pourquoi les hématies du donneur s'agglutinent-elles chez le receveur ? Option correcte : les agglutinines du receveur fixent les agglutinogènes du donneur. Distracteurs : les agglutinines du donneur fixent les agglutinogènes du receveur ; les HLA du donneur diffèrent ; les hématies se reconnaissent entre elles.

## النص على الشاشة
> Pourquoi les hématies du donneur s'agglutinent-elles ?

المصطلحات الفرنسية: Agglutination, Agglutinines du receveur

## التعليق الصوتي
> Petit test. Lors d'une transfusion, pourquoi les hématies du donneur peuvent-elles s'agglutiner chez le receveur ? Prenez le temps de réfléchir. Oui : les agglutinines du receveur rencontrent les agglutinogènes du donneur, jamais l'inverse. Les anticorps du donneur, dilués dans le plasma, ne comptent pas. Voilà le piège classique du bac.

## العناصر
- مكوّنات: QuizCard, CalloutBadge
- أيقونات: test-tubes, check-circle

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (preview.png)
