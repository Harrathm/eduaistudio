# S07 — Régression linéaire : prédire un prix continu

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Apprentissage Supervisé : Classification et Régression |
| لغة الدرس | fr |
| المدة | 43.5 ث (1305 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Plan 2D Manim : axes Surface en m² (x) et Prix en euros (y). Six points du nuage issus du document (dont 100 m² → 252 000 € et 110 m² → 300 000 €) apparaissent en blanc. Une droite de meilleure adéquation se trace, avec les écarts verticaux (résidus) en pointillés fins vers la droite. Aucune équation chiffrée n'est affichée : seule l'annotation « pente = prix par m² supplémentaire ». Puis une maison de 105 m² est projetée verticalement sur la droite, et une ligne horizontale mène à l'axe des prix : « ≈ 288 000 € ».

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
Basé sur engines/manim/templates/formula_scene.py. Scatter en LaggedStart, droite en Create (ease-out-expo), résidus en stagger court. Pas d'écriture d'équation numérique. Projection : ligne verticale puis horizontale animées, étiquette finale en fondu. Pause de 0,5 s après l'apparition de 288 000 €.

## النص على الشاشة
> 100 m² → 252 000 € | 105 m² → ≈ 288 000 €

المصطلحات الفرنسية: Régression, Droite de régression, Pente

## التعليق الصوتي
> Passons à la régression. Ici, la sortie est un prix, une valeur continue, et l'entrée est la surface en mètres carrés. Dans l'exemple du document, une maison de 100 m² vaut 252 000 euros. Le nuage de points montre la relation : plus la surface augmente, plus le prix monte. La droite de meilleure adéquation résume cette tendance et minimise l'écart avec les points observés. Sa pente représente le prix par mètre carré supplémentaire. Pour une nouvelle maison de 105 m², on lit sur la droite environ 288 000 euros. La sortie est un nombre, pas une classe : voilà la différence avec la classification.

## العناصر
- مكوّنات: engines/manim/templates/formula_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
