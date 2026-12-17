# S07 — Jour 3 — Classification et le plus proche voisin

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | Jour 3 — La classification |
| لغة الدرس | fr |
| المدة | 35 ث (1050 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Écran divisé en deux : points bleus et rouges d'un côté, nouveau point à classer de l'autre, avec trois flèches vers les k=3 voisins les plus proches.

## ملاحظات الحركة
ComparisonSplit avec deux faces ; SmartArrow trois flèches vers les voisins ; badge k=3 s'affiche au centre.

## النص على الشاشة
> Classification : classe discrète

المصطلحات الفرنسية: Classification, Label (étiquette)

## التعليق الصوتي
> La classification prédit une classe discrète, par exemple spam ou non-spam, chat ou chien, malade ou sain. Le plus proche voisin regarde les k voisins les plus proches d'un nouveau point. Dans l'exemple du livre, k vaut 3 voisins pour voter la classe majoritaire. Le modèle attribue au point la classe la plus fréquente parmi ses voisins. Le vote des voisins décide de la classe, sans équation complexe à résoudre. C'est simple, visuel, et efficace pour reconnaître des images ou filtrer des e-mails indésirables.

## العناصر
- مكوّنات: ComparisonSplit, SmartArrow
- أيقونات: check-circle

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
