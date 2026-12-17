# S10 — Jour 6 — Apprentissage par renforcement (Q-learning)

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | Jour 6 — L'apprentissage par renforcement |
| لغة الدرس | fr |
| المدة | 39 ث (1170 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Robot dans un labyrinthe avec flèches état→action→récompense, badge +1 à la sortie, et compteur des mille épisodes en bas.

## ملاحظات الحركة
SmartArrow bouclant entre les quatre nœuds ; badge récompense qui apparaît à la sortie ; CounterStat des épisodes.

## النص على الشاشة
> Q-learning : agent, état, action, récompense

المصطلحات الفرنسية: Apprentissage par renforcement

## التعليق الصوتي
> L'agent apprend par essais et erreurs dans un environnement, guidé par des récompenses positives ou négatives plutôt que par des exemples étiquetés. Dans l'exemple Q-learning, un vaisseau spatial s'entraîne sur mille épisodes, chacun limité à mille pas maximum. Le facteur de dévalorisation γ vaut 0,99 et le taux d'apprentissage α vaut 0,1. L'agent reçoit une récompense positive quand il se rapproche de la sortie et négative à chaque déplacement, apprenant ainsi le chemin le plus court vers la sortie du labyrinthe. Le vaisseau explore, échoue, réussit, et affine sa stratégie à chaque nouvel épisode.

## العناصر
- مكوّنات: SmartArrow, CounterStat
- أيقونات: activity

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
