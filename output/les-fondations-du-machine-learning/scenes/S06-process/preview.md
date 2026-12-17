# S06 — Classification supervisée : la droite séparatrice

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Apprentissage Supervisé : Classification et Régression |
| لغة الدرس | fr |
| المدة | 41.0 ث (1230 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Plan 2D Manim, axes Taille (x) et Poids (y) gradués et nommés. Points bleus pour les chats, points orange pour les chiens, disposés en deux nuages. Une droite de séparation se trace progressivement et partage le plan en deux régions teintées légèrement (bleu pâle à gauche, orange pâle à droite). Le nouvel animal (Taille 105, Poids 140) apparaît en point blanc cerclé, tombe dans la région orange ; Circumscribe orange, puis étiquette « Prédiction : Chien ». Mention discrète sous l'axe : « frontière apprise ».

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
Basé sur engines/manim/templates/diagram_scene.py. Création des axes, puis LaggedStart des points par classe. La droite est tracée par Create (animation linéaire, pas de rebond). Remplissage des deux régions en fondu à 60 %. Circumscribe sur le nouveau point, pause de 0,5 s après le tracé de la frontière.

## النص على الشاشة
> Une droite sépare chats et chiens | (105, 140) → Chien

المصطلحات الفرنسية: Classification, Frontière de décision, Features

## التعليق الصوتي
> Voyons la classification en action. Chaque point est un animal : bleus pour les chats, orange pour les chiens, avec deux features, la taille et le poids. Le modèle apprend une frontière de décision, ici une droite qui sépare le plan en deux régions. Notre nouvel animal, taille 105, poids 140, tombe du côté orange. Prédiction : chien. Selon l'algorithme, cette frontière peut être plus complexe, courbe ou même discontinue ; l'essentiel est qu'elle partage l'espace des features. Plus le nouvel animal est proche des chiens, plus la prédiction paraît naturelle, mais c'est bien la frontière apprise qui décide.

## العناصر
- مكوّنات: engines/manim/templates/diagram_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
