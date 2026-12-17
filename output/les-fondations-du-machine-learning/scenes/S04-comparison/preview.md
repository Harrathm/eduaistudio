# S04 — Comparaison des 3 paradigmes

| الحقل | القيمة |
|---|---|
| النوع | comparison |
| المحرك | remotion |
| الفصل | Les 3 types d'apprentissage automatique |
| لغة الدرس | fr |
| المدة | 35.5 ث (1065 إطاراً) |
| الانتقال | slide ← في / slide ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Écran divisé en trois colonnes égales (ComparisonSplit). Colonne 1 Supervisé : icône professeur, mention « Données étiquetées (X, y) », exemple « Chien / Chat ». Colonne 2 Non-Supervisé : icône loupe, mention « Features seules (X) », exemple « Groupes d'objets proches ». Colonne 3 Renforcement : icône manette, mention « Agent + Environnement », exemple « Action → Récompense ». Chaque colonne s'illumine d'un liseré orange #FF6B2B au moment de son explication, sans glow.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
ComparisonSplit 3 colonnes en stagger 15 frames (ease-out-expo). SmartArrow pour le flux entrée → sortie dans chaque colonne. LowerThird fixe en bas rappelant le nom du paradigme actif, synchronisé sur le voiceover.

## النص على الشاشة
> Supervisé : étiquettes | Non-supervisé : clusters | Renforcement : récompense

المصطلحات الفرنسية: Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Features, Label

## التعليق الصوتي
> Trois grandes familles. L'apprentissage supervisé ressemble à un élève avec un professeur : on fournit les bonnes réponses, les labels, pour qu'il apprenne à prédire. L'apprentissage non-supervisé est un explorateur sans carte : il reçoit seulement les features, et découvre seul des groupes, des clusters. L'apprentissage par renforcement est un joueur : un agent agit sur un environnement et reçoit une récompense, positive ou négative. Avec des étiquettes, on prédit ; sans étiquettes, on découvre ; avec des récompenses, on apprend par essais et erreurs.

## العناصر
- مكوّنات: ComparisonSplit, SmartArrow, LowerThird
- أيقونات: teacher, magnifying-glass, game-controller

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
