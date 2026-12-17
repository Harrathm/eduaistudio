# S10 — Le trajet en quatre segments

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Les voies spermatiques |
| لغة الدرس | fr |
| المدة | 40.5 ث (1215 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Schéma linéaire LTR fond navy : à gauche, dans une coupe de testicule simplifiée, une station amont étiquetée « tube droit → rete testis → canaux efférents », posée juste avant la sortie du testicule. Puis quatre nœuds numérotés orange alignés de gauche à droite — 1 épididyme (boucle compacte), 2 canal déférent (long couloir annoté « ≈ 40 cm »), 3 canal éjaculateur (segment court), 4 urètre (tube clair traversant prostate et pénis schématiques). Un point crème (spermatozoïde) part de la station amont, traverse le rete testis et les canaux efférents, puis avance de station en station en laissant un trait orange ; la station active est entourée d'un cercle crème. Légende crème en bas : tube droit → rete testis → canaux efférents → épididyme → canal déférent → canal éjaculateur → urètre.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
process_scene.py : tracé de la station amont et de ses trois étiquettes en 18 images, puis LaggedStart des quatre nœuds (6 images d'écart), flèches courbes tracées en 400 ms, déplacement du point crème de la station amont vers la station 1 puis de station en station (2 s par saut), Circumscribe sur la station active ; coupes internes toutes les 4 à 5 s ; pause d'1 s sur le nœud 4 avant la légende.

## النص على الشاشة
> Du tube droit à l'urètre : rete testis, canaux efférents, épididyme

المصطلحات الفرنسية: Tube droit, Rete testis, Canaux efférents, Épididyme, Canal déférent, Canal éjaculateur, Urètre

## التعليق الصوتي
> Suivons un spermatozoïde. Il quitte le tubule séminifère par le tube droit, puis gagne le rete testis. Les canaux efférents le mènent à la tête de l'épididyme. Premier segment : l'épididyme, où il achève sa maturation. Deuxième segment : le canal déférent, long d'environ quarante centimètres. Il monte dans le cordon spermatique. Troisième segment : le canal éjaculateur, court, formé avec le conduit de la vésicule séminale. Quatrième segment : l'urètre, conduit commun, qui traverse la prostate puis le pénis. Quatre stations, un seul trajet. Les spermatozoïdes ne passent ni par les uretères ni par la vessie.

## العناصر
- مكوّنات: engines/manim/templates/process_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث (40,67 ث mesurée)
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (previewCommand) — preview.mp4 نسخة من رندر -ql
