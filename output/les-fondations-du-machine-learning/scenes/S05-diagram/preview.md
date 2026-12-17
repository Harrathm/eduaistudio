# S05 — Données d'entraînement : Features et Labels

| الحقل | القيمة |
|---|---|
| النوع | diagram |
| المحرك | remotion |
| الفصل | Les 3 types d'apprentissage automatique |
| لغة الدرس | fr |
| المدة | 39.5 ث (1185 إطاراً) |
| الانتقال | slide ← في / slide ← خارج |
| اللوحة | 03 — عناصر التصميم: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire) |

## الوصف البصري
Tableau type feuille de calcul (composant Table) : colonnes Taille et Poids en features (accent bleu froid), colonne Classe en label (accent vert). Les lignes du jeu d'exemples se remplissent une à une. Une ligne finale, séparée par un filet orange, porte un nouvel animal : Taille 105, Poids 140, colonne Classe = « ? » en orange. Une flèche SmartArrow mène du tableau au bloc « Modèle », puis du bloc à l'encadré « Prédiction : Chien ».

## التصميم (design v2 — اللوحة 03)
> عناصر: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire)

Lower third Navy 85 à filet orange, puis médaillon d'écosystème tunisien (oasis) ou document réel cadré ; le schéma principal s'annote par étiquettes à filet — chaque nouveau terme = une ancre Orange 100 + puce de vocabulaire. Le contexte s'ancre en Tunisie.

## ملاحظات الحركة
Tableau révélé ligne par ligne (stagger 8 frames, ease-out-expo). Dernière ligne surlignée en surface #1A2E4A. SmartArrow tableau → modèle → prédiction. FormulaCard « Features (X) → Modèle → Label (y) » en bas à droite. Aucun clignotement du point d'interrogation.

## النص على الشاشة
> Features : Taille, Poids | Label : Chien ou Chat | Nouvel animal : 105, 140

المصطلحات الفرنسية: Features, Label, Données d'entraînement

## التعليق الصوتي
> Regardons la structure des données. En classification, chaque exemple a des features, ici la taille et le poids, et un label, la classe : chien ou chat. Le modèle apprend la relation entre ces features et ce label. Une fois entraîné, on lui présente un nouvel animal : taille 105, poids 140. Il prédit : chien. Les features sont vos variables d'entrée, le label est votre cible. En régression, le label ne sera plus une classe mais un nombre continu, comme un prix en euros. Tout l'entraînement consiste à relier les features à cette cible.

## العناصر
- مكوّنات: Table, SmartArrow, FormulaCard, LowerThird
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
