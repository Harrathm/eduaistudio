# S10 — Boucle agent-environnement (RL)

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Apprentissage par Renforcement |
| لغة الدرس | fr |
| المدة | 41.5 ث (1245 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Diagramme en boucle Manim sur fond navy. Nœud Agent à gauche (carré orange #FF6B2B, texte « Agent »), nœud Action en haut, nœud Environnement à droite (carré surface #1A2E4A, texte « Environnement »), nœud État en bas. Flèche Agent → Action, flèche Action → Environnement, flèche Environnement → État, flèche État → Agent, formant un cycle fermé. Depuis le nœud Environnement, une flèche orange en pointillé revient vers l'Agent et porte le badge « Récompense +1 / −1 ». Au centre, une petite grille de labyrinthe avec un pion, pour illustrer l'état.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
Basé sur engines/manim/templates/diagram_scene.py. Les quatre nœuds apparaissent en LaggedStart, puis les flèches du cycle sont tracées une à une (Create, ease-out-expo). Le badge Récompense apparaît en dernier, avec +1 en vert et −1 en rouge clignotés une seule fois. Pause de 0,5 s sur le badge. Aucun compteur, aucune formule.

## النص على الشاشة
> Agent → Action → Environnement → État | Récompense +1 / −1

المصطلحات الفرنسية: Apprentissage par Renforcement, Agent, Environnement, État, Action, Récompense

## التعليق الصوتي
> L'apprentissage par renforcement repose sur une boucle à cinq éléments. L'agent est celui qui décide. L'environnement est le monde avec lequel il interagit. À chaque instant, l'agent perçoit un état, par exemple sa position dans un labyrinthe. Il choisit alors une action : avancer, tourner à gauche, tourner à droite. L'environnement réagit, met à jour l'état et renvoie une récompense : plus un si l'action rapproche du but, moins un sinon. L'agent recommence et ajuste ses choix selon les conséquences de ses actions. C'est l'apprentissage par essais et erreurs : personne ne lui fournit la bonne action, il la découvre.

## العناصر
- مكوّنات: engines/manim/templates/diagram_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
