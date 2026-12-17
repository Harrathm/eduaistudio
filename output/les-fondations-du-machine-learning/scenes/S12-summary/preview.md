# S12 — Synthèse : carte récapitulative des 3 types

| الحقل | القيمة |
|---|---|
| النوع | summary |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 37.0 ث (1110 إطاراً) |
| الانتقال | slide ← في / fade ← خارج |
| اللوحة | 05 — عناصر التصميم: scoreCard (gabarit) |

## الوصف البصري
SummaryMap à trois colonnes. Colonne 1 Supervisé : ligne Entrée « features + labels (taille, poids) », ligne Sortie « classe ou prix », ligne Usage « prédire ». Colonne 2 Non-Supervisé : Entrée « features seules », Sortie « clusters », Usage « explorer ». Colonne 3 Renforcement : Entrée « état », Sortie « action », Usage « décider par essais », avec un petit pictogramme Agent ↔ Environnement et la mention « récompense » sur la flèche de retour. Bandeau final en bas : « 3 portes, 1 objectif : apprendre des régularités ».

## التصميم (design v2 — اللوحة 05)
> عناصر: scoreCard (gabarit)

Carte récapitulative claire sur navy : 2-3 points essentiels, chacun précédé d'une pastille Orange 100 à texte navy, chiffres clés en Orange 60. Apparition posée, une puce à la fois — le calme avant le CTA.

## ملاحظات الحركة
SummaryMap 3 colonnes en stagger 10 frames. Chaque carte révèle ses trois lignes en KineticText. Le pictogramme Agent ↔ Environnement se dessine en dernier (SmartArrow). Bandeau final en fondu. Pas de zoom supérieur à 110 %.

## النص على الشاشة
> Supervisé : X + y | Non-supervisé : X → clusters | RL : agent ↔ environnement

المصطلحات الفرنسية: Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Features, Label, Cluster, Agent, Environnement, État, Action, Récompense

## التعليق الصوتي
> Récapitulons. Supervisé : des features comme la taille et le poids, des labels, et une sortie qui peut être une classe, chien ou chat, ou un prix. Non-supervisé : seulement des features, et des clusters découverts sans étiquettes. Renforcement : un agent et un environnement qui échangent état, action et récompense jusqu'à la bonne stratégie. Trois approches, trois types de données, trois usages, un même cœur : tirer des régularités des données pour généraliser. La suite aborde les algorithmes concrets : régression, classification, clustering et réseaux de neurones profonds.

## العناصر
- مكوّنات: SummaryMap, KineticText
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
