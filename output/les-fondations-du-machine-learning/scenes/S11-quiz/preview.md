# S11 — Quiz : Vérification des acquis

| الحقل | القيمة |
|---|---|
| النوع | quiz |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 39.0 ث (1170 إطاراً) |
| الانتقال | slide ← في / slide ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
QuizCard Remotion sur fond navy. Question centrale en blanc : « Un modèle prédit le prix d'une maison selon sa surface. Quel type d'apprentissage ? ». Trois options en cartes : A) Classification, B) Régression, C) Renforcement. Un anneau de compte à rebours de 15 s se vide autour de la question. Après la pause, la carte B reçoit un liseré vert et l'encadré d'explication « Prix = valeur continue → Régression » apparaît en bas.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
QuizCard : question en KineticText, options en stagger 8 frames. Anneau de timer animé (stroke-dashoffset). Pause de 3 s avant révélation. Bonne réponse soulignée en vert, sans glow. Explication en fondu. LowerThird « Régression : sortie continue ».

## النص على الشاشة
> Prix maison → ? A) Classification B) Régression C) Renforcement

المصطلحات الفرنسية: Régression, Classification, Apprentissage par Renforcement

## التعليق الصوتي
> Petit test. Un modèle prédit le prix d'une maison selon sa surface : quel type d'apprentissage ? Classification, régression ou renforcement ? Réfléchis. Trois, deux, un. C'est la régression : le prix est un nombre continu, pas une classe. En classification, on prédit une étiquette discrète. En renforcement, il y a interaction avec un environnement et récompense. Ce réflexe, regarder la nature de la sortie attendue, est le premier geste à acquérir : classe, valeur continue, ou décisions successives récompensées.

## العناصر
- مكوّنات: QuizCard, LowerThird
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
