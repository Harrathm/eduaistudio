# S09 — Visualisation : frontière de décision et clusters

| الحقل | القيمة |
|---|---|
| النوع | diagram |
| المحرك | remotion |
| الفصل | Apprentissage Non-Supervisé et Visualisation |
| لغة الدرس | fr |
| المدة | 41.5 ث (1245 إطاراً) |
| الانتقال | slide ← في / slide ← خارج |
| اللوحة | 03 — عناصر التصميم: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire) |

## الوصف البصري
Deux panneaux côte à côte (ComparisonSplit), mêmes axes Taille et Poids dans les deux. Panneau gauche « Supervisé » : deux régions teintées séparées par une droite, points chats et chiens, légende « Régions de prédiction ». Panneau droit « Non-supervisé » : mêmes points sans couleur de classe, deux ellipses de clusters, légende « Groupes découverts ». Une flèche fine entre les deux panneaux porte le texte « Même données, questions différentes ». LowerThird : « Frontière explicite | Structure découverte ».

## التصميم (design v2 — اللوحة 03)
> عناصر: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire)

Lower third Navy 85 à filet orange, puis médaillon d'écosystème tunisien (oasis) ou document réel cadré ; le schéma principal s'annote par étiquettes à filet — chaque nouveau terme = une ancre Orange 100 + puce de vocabulaire. Le contexte s'ancre en Tunisie.

## ملاحظات الحركة
ComparisonSplit 2 panneaux, entrée en wipe léger. Panneau gauche : la droite se trace en Create ; panneau droit : ellipses en fondu. Chips de légende en stagger 6 frames. LowerThird synchronisé au dernier tiers du voiceover. Easing ease-out-expo uniquement.

## النص على الشاشة
> Supervisé : frontière explicite | Non-supervisé : clusters découverts

المصطلحات الفرنسية: Frontière de décision, Cluster, Classification, Apprentissage Non-Supervisé

## التعليق الصوتي
> Comparons les deux visuels. À gauche, la classification supervisée : les deux features, taille et poids, des chats et des chiens, et une frontière explicite qui sépare leurs régions. À droite, le non-supervisé : mêmes axes, mêmes points sans couleur de classe, mais des clusters qui émergent de la densité. Les questions diffèrent : quelle classe pour ce point, ou quels groupes naturels existent dans ces données ? Savoir lire les deux représentations, avec des axes nommés, une frontière explicite ou des clusters implicites, te servira pour toute la série. Avant de coder, sache quelle question ton graphique doit répondre.

## العناصر
- مكوّنات: ComparisonSplit, SmartArrow, LowerThird
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
