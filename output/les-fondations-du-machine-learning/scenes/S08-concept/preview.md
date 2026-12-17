# S08 — Apprentissage non-supervisé : regroupement (clustering)

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | Apprentissage Non-Supervisé et Visualisation |
| لغة الدرس | fr |
| المدة | 39.5 ث (1185 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 03 — عناصر التصميم: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire) |

## الوصف البصري
Points gris neutres dispersés sur fond navy, sans aucune étiquette de classe. Par attraction progressive, ils se rassemblent en deux îlots colorés distincts, cerclés de deux ellipses translucides légendées « Cluster 1 » et « Cluster 2 ». Titre en haut : « Clustering : découvrir une structure sans étiquettes ». En bas, chips de texte : K-means, DBSCAN, clustering hiérarchique. Aucune frontière droite affichée.

## التصميم (design v2 — اللوحة 03)
> عناصر: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire)

Lower third Navy 85 à filet orange, puis médaillon d'écosystème tunisien (oasis) ou document réel cadré ; le schéma principal s'annote par étiquettes à filet — chaque nouveau terme = une ancre Orange 100 + puce de vocabulaire. Le contexte s'ancre en Tunisie.

## ملاحظات الحركة
Simulation de particules avec forces d'attraction : convergence en 3 s (ease-out-expo). Passage du gris aux couleurs de cluster en fondu progressif. Chips d'algorithmes en stagger 6 frames. LowerThird « Pas d'étiquettes → découverte autonome ». Aucun glow.

## النص على الشاشة
> Clustering : des groupes se forment sans étiquettes

المصطلحات الفرنسية: Apprentissage Non-Supervisé, Clustering, Cluster

## التعليق الصوتي
> L'apprentissage non-supervisé, c'est l'exploration sans carte. Au départ, des points sans étiquette. L'algorithme, K-means, DBSCAN ou clustering hiérarchique, découvre seul des regroupements naturels : des clusters. Ces groupes révèlent une structure que personne n'avait fournie. C'est utile pour segmenter des clients, repérer des anomalies ou compresser des images, et pour préparer un modèle supervisé. Un cluster n'est pas une vérité imposée : c'est un regroupement que les données suggèrent. Deux algorithmes différents peuvent d'ailleurs proposer des découpages légèrement différents sur les mêmes points.

## العناصر
- مكوّنات: ComparisonSplit, LowerThird
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
