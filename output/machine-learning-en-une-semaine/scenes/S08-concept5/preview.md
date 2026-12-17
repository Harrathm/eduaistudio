# S08 — Jour 4 — Clustering K-Means et méthode du coude

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | Jour 4 — Le clustering |
| لغة الدرس | fr |
| المدة | 34 ث (1020 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Nuage de points avec trois aimants (centroïdes) qui se déplacent vers le centre de leur groupe, puis un graphique en coude montrant K=4 optimal.

## ملاحظات الحركة
SmartArrow des points vers les centroïdes ; BarChart du coude qui se dessine ; badge K=4 mis en évidence.

## النص على الشاشة
> Clustering K-Means, K = 4

المصطلحات الفرنسية: Clustering (regroupement)

## التعليق الصوتي
> Le clustering regroupe des données similaires sans classe prédéfinie, sans étiquette de vérité terrain. L'algorithme K-Means place des centroïdes qui attirent les points voisins, puis se déplacent au centre de leur groupe jusqu'à se stabiliser. Chaque centre attire ses points comme un aimant, puis se recentre sur la moyenne du groupe. La méthode du coude choisit le nombre optimal de clusters. Dans l'exemple du livre, la méthode du coude identifie K égal à 4 clusters optimaux pour le jeu de données.

## العناصر
- مكوّنات: SmartArrow, BarChart
- أيقونات: layers

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
