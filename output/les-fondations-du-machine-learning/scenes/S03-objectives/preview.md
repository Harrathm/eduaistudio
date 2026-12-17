# S03 — Objectifs de la leçon

| الحقل | القيمة |
|---|---|
| النوع | objectives |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 36.5 ث (1095 إطاراً) |
| الانتقال | slide ← في / slide ← خارج |
| اللوحة | 02 — عناصر التصميم: badgePanel · characters · chatBubbles · chipRow |

## الوصف البصري
Carte chapitre (ChapterCard) sur fond surface #1A2E4A. Titre blanc « Ce que vous allez comprendre ». Liste de cinq items révélés un par un, puce orange #FF6B2B à gauche, texte Inter blanc, alignement LTR : 1) Différencier supervisé, non-supervisé, renforcement. 2) Expliquer la classification avec l'exemple chien vs chat. 3) Expliquer la régression avec le prix d'une maison selon sa surface. 4) Identifier les composants de la boucle agent-environnement : agent, environnement, état, action, récompense. 5) Interpréter frontière de décision et clusters.

## التصميم (design v2 — اللوحة 02)
> عناصر: badgePanel · characters · chatBubbles · chipRow

Colonne centrale : badge Programme Officiel (fanion) → question de l'élève en très grand blanc soulignée Orange 100 → chiffre clé Orange 60. Duo enseignante-élève en cluster latéral, bulle du tuteur IA en réponse. Rangée de puces annonçant le contenu, stagger 6 images.

## ملاحظات الحركة
ChapterCard en entrée slide depuis la droite (ease-out-expo). Chaque item en KineticText, stagger 12 frames. Puce orange en fondu simple, sans pulsation. L'item 4 est mis en évidence une fois tous les autres affichés.

## النص على الشاشة
> 5 objectifs : 3 familles, classification, régression, boucle agent-environnement, visualisation

المصطلحات الفرنسية: Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Classification, Régression, Frontière de décision

## التعليق الصوتي
> Dans cette leçon, vous saurez distinguer les trois grandes familles d'apprentissage. Vous expliquerez la classification avec l'exemple chien contre chat, puis la régression avec le prix d'une maison selon sa surface. Vous identifierez les composants de la boucle agent-environnement : agent, environnement, état, action, récompense. Enfin, vous interpréterez une frontière de décision et des clusters sur un graphique 2D. À la fin, vous saurez poser la bonne question selon vos données : des exemples corrigés, des données sans étiquette, ou un système qui décide par étapes ?

## العناصر
- مكوّنات: ChapterCard, KineticText
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
