# Storyboard — Les fondations du machine learning

- **Format :** lesson-full (360–480 s)
- **Langue :** fr (LTR, 150 wpm) · **FPS :** 30 · **Résolution :** 1920×1080
- **Durée totale :** 452.5 s (7:32) · **Mots voiceover :** 1084 · **Scènes :** 13
- **Charte :** navy #0D1B2A / surface #1A2E4A / orange #FF6B2B · easing ease-out-expo · stagger 6 frames · zoom ≤ 110 % · pas de glow · ≤ 12 mots par élément écran

## Tableau des scènes

| # | Titre | Type | Moteur | Début | Durée | Mots | Résumé visuel |
|---|---|---|---|---|---|---|---|
| S01 | Ouverture — Les fondations du machine learning | intro | remotion | 0.0 s | 14.5 s | 33 | Fond navy #0D1B2A parfaitement uni, direction LTR. Logotype EDUAI Learning posé net au centre (AI en italique orange #FF6B2B, sans halo ni… |
| S02 | Hook : une machine peut-elle apprendre seule ? | hook | remotion | 14.5 s | 31.0 s | 74 | Fond navy #0D1B2A. Question au centre en Playfair Display orange #FF6B2B : « Une machine peut-elle apprendre seule ? ». Trois icônes appara… |
| S03 | Objectifs de la leçon | objectives | remotion | 45.5 s | 36.5 s | 87 | Carte chapitre (ChapterCard) sur fond surface #1A2E4A. Titre blanc « Ce que vous allez comprendre ». Liste de cinq items révélés un par un,… |
| S04 | Comparaison des 3 paradigmes | comparison | remotion | 82.0 s | 35.5 s | 85 | Écran divisé en trois colonnes égales (ComparisonSplit). Colonne 1 Supervisé : icône professeur, mention « Données étiquetées (X, y) », exe… |
| S05 | Données d'entraînement : Features et Labels | diagram | remotion | 117.5 s | 39.5 s | 95 | Tableau type feuille de calcul (composant Table) : colonnes Taille et Poids en features (accent bleu froid), colonne Classe en label (accen… |
| S06 | Classification supervisée : la droite séparatrice | process | manim | 157.0 s | 41.0 s | 99 | Plan 2D Manim, axes Taille (x) et Poids (y) gradués et nommés. Points bleus pour les chats, points orange pour les chiens, disposés en deux… |
| S07 | Régression linéaire : prédire un prix continu | process | manim | 198.0 s | 43.5 s | 105 | Plan 2D Manim : axes Surface en m² (x) et Prix en euros (y). Six points du nuage issus du document (dont 100 m² → 252 000 € et 110 m² → 300… |
| S08 | Apprentissage non-supervisé : regroupement (clustering) | concept | remotion | 241.5 s | 34.5 s | 83 | Points gris neutres dispersés sur fond navy, sans aucune étiquette de classe. Par attraction progressive, ils se rassemblent en deux îlots… |
| S09 | Visualisation : frontière de décision et clusters | diagram | remotion | 276.0 s | 41.5 s | 100 | Deux panneaux côte à côte (ComparisonSplit), mêmes axes Taille et Poids dans les deux. Panneau gauche « Supervisé » : deux régions teintées… |
| S10 | Boucle agent-environnement (RL) | process | manim | 317.5 s | 41.5 s | 100 | Diagramme en boucle Manim sur fond navy. Nœud Agent à gauche (carré orange #FF6B2B, texte « Agent »), nœud Action en haut, nœud Environneme… |
| S11 | Quiz : Vérification des acquis | quiz | remotion | 359.0 s | 33.5 s | 80 | QuizCard Remotion sur fond navy. Question centrale en blanc : « Un modèle prédit le prix d'une maison selon sa surface. Quel type d'apprent… |
| S12 | Synthèse : carte récapitulative des 3 types | summary | remotion | 392.5 s | 37.0 s | 89 | SummaryMap à trois colonnes. Colonne 1 Supervisé : ligne Entrée « features + labels (taille, poids) », ligne Sortie « classe ou prix », lig… |
| S13 | Outro : EndCard | outro | remotion | 429.5 s | 23.0 s | 54 | EndCard Remotion : logotype EDUAI Learning centré, bouton « S'abonner » qui monte en fondu, puis carte « La suite : les algorithmes concret… |

## Détail par scène

### S01 — Ouverture — Les fondations du machine learning (intro · remotion · 0.0–14.5 s · 0:00→0:14)

- **Visuel :** Fond navy #0D1B2A parfaitement uni, direction LTR. Logotype EDUAI Learning posé net au centre (AI en italique orange #FF6B2B, sans halo ni glow). En dessous, titre Playfair Display blanc « Les fondations du machine learning », puis un badge orange à texte navy : « Module 1 · Apprentissage automatique avec Python ». Entrée ease-out-expo, aucun rebond, partie animée du générique sous 90 frames.
- **Animation :** AnimatedTitle sur le titre principal (slide-up 24px, ease-out-expo, 30 frames), badge en fondu à 1 s avec stagger 6 frames. Aucune pulsation sur le logotype. Zoom progressif plafonné à 110 %.
- **Texte écran (fr) :** Les fondations du machine learning — Module 1
- **Termes :** Machine Learning, Apprentissage automatique
- **Faits utilisés :** —
- **Voiceover (33 mots) :** Bienvenue dans la série Apprentissage automatique avec Python. Premier module : les fondations du machine learning. Comment une machine peut-elle apprendre sans qu'on lui dicte chaque réponse ? C'est notre point de départ.
- **Rationale :** Générique d'ouverture avec titre et badge de série — Remotion AnimatedTitle, sous 90 frames animées

### S02 — Hook : une machine peut-elle apprendre seule ? (hook · remotion · 14.5–45.5 s · 0:14→0:46)

- **Visuel :** Fond navy #0D1B2A. Question au centre en Playfair Display orange #FF6B2B : « Une machine peut-elle apprendre seule ? ». Trois icônes apparaissent en cascade sous la question : une bulle de dialogue (assistant conversationnel), une voiture, un damier de jeu de dames. Un bandeau surface #1A2E4A apparaît ensuite avec le texte « La réponse : Machine Learning », et le repère « 1959 » s'affiche en CounterStat à droite du damier.
- **Animation :** AnimatedTitle pour la question (slide-up, ease-out-expo). Icônes Icon en stagger 6 frames. Bandeau réponse en fondu à 3 s. CounterStat 1959 en 24 frames, easing ease-out-expo, sans glow.
- **Texte écran (fr) :** Une machine peut-elle apprendre seule ?
- **Termes :** Machine Learning, Apprentissage automatique
- **Faits utilisés :** F08
- **Voiceover (74 mots) :** Une voiture peut-elle apprendre à freiner seule ? Comment un assistant répond-il sans qu'on code chaque phrase ? La réponse tient en deux mots : machine learning. En 1959, Arthur Samuel fait déjà apprendre à un programme le jeu de dames. La machine n'exécute plus seulement des règles : elle tire des régularités de ses exemples. Dans cette vidéo, vous posez les fondations : les trois grandes familles, puis la classification et la régression.
- **Rationale :** Hook par question concrète + repère historique vérifié (Samuel, 1959) — Remotion pour texte animé et icônes légères

### S03 — Objectifs de la leçon (objectives · remotion · 45.5–82.0 s · 0:46→1:22)

- **Visuel :** Carte chapitre (ChapterCard) sur fond surface #1A2E4A. Titre blanc « Ce que vous allez comprendre ». Liste de cinq items révélés un par un, puce orange #FF6B2B à gauche, texte Inter blanc, alignement LTR : 1) Différencier supervisé, non-supervisé, renforcement. 2) Expliquer la classification avec l'exemple chien vs chat. 3) Expliquer la régression avec le prix d'une maison selon sa surface. 4) Identifier les composants de la boucle agent-environnement : agent, environnement, état, action, récompense. 5) Interpréter frontière de décision et clusters.
- **Animation :** ChapterCard en entrée slide depuis la droite (ease-out-expo). Chaque item en KineticText, stagger 12 frames. Puce orange en fondu simple, sans pulsation. L'item 4 est mis en évidence une fois tous les autres affichés.
- **Texte écran (fr) :** 5 objectifs : 3 familles, classification, régression, boucle agent-environnement, visualisation
- **Termes :** Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Classification, Régression, Frontière de décision
- **Faits utilisés :** —
- **Voiceover (87 mots) :** Dans cette leçon, vous saurez distinguer les trois grandes familles d'apprentissage. Vous expliquerez la classification avec l'exemple chien contre chat, puis la régression avec le prix d'une maison selon sa surface. Vous identifierez les composants de la boucle agent-environnement : agent, environnement, état, action, récompense. Enfin, vous interpréterez une frontière de décision et des clusters sur un graphique 2D. À la fin, vous saurez poser la bonne question selon vos données : des exemples corrigés, des données sans étiquette, ou un système qui décide par étapes ?
- **Rationale :** Carte d'objectifs alignée sur lesson.json.objectives (5 items, composants RL corrigés) — Remotion ChapterCard + KineticText

### S04 — Comparaison des 3 paradigmes (comparison · remotion · 82.0–117.5 s · 1:22→1:58 · chapitre C1)

- **Visuel :** Écran divisé en trois colonnes égales (ComparisonSplit). Colonne 1 Supervisé : icône professeur, mention « Données étiquetées (X, y) », exemple « Chien / Chat ». Colonne 2 Non-Supervisé : icône loupe, mention « Features seules (X) », exemple « Groupes d'objets proches ». Colonne 3 Renforcement : icône manette, mention « Agent + Environnement », exemple « Action → Récompense ». Chaque colonne s'illumine d'un liseré orange #FF6B2B au moment de son explication, sans glow.
- **Animation :** ComparisonSplit 3 colonnes en stagger 15 frames (ease-out-expo). SmartArrow pour le flux entrée → sortie dans chaque colonne. LowerThird fixe en bas rappelant le nom du paradigme actif, synchronisé sur le voiceover.
- **Texte écran (fr) :** Supervisé : étiquettes | Non-supervisé : clusters | Renforcement : récompense
- **Termes :** Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Features, Label
- **Faits utilisés :** F01
- **Voiceover (85 mots) :** Trois grandes familles. L'apprentissage supervisé ressemble à un élève avec un professeur : on fournit les bonnes réponses, les labels, pour qu'il apprenne à prédire. L'apprentissage non-supervisé est un explorateur sans carte : il reçoit seulement les features, et découvre seul des groupes, des clusters. L'apprentissage par renforcement est un joueur : un agent agit sur un environnement et reçoit une récompense, positive ou négative. Avec des étiquettes, on prédit ; sans étiquettes, on découvre ; avec des récompenses, on apprend par essais et erreurs.
- **Rationale :** Comparaison des trois paradigmes côte à côte — Remotion ComparisonSplit pour un tableau synchrone avec le voiceover

### S05 — Données d'entraînement : Features et Labels (diagram · remotion · 117.5–157.0 s · 1:58→2:37 · chapitre C1)

- **Visuel :** Tableau type feuille de calcul (composant Table) : colonnes Taille et Poids en features (accent bleu froid), colonne Classe en label (accent vert). Les lignes du jeu d'exemples se remplissent une à une. Une ligne finale, séparée par un filet orange, porte un nouvel animal : Taille 105, Poids 140, colonne Classe = « ? » en orange. Une flèche SmartArrow mène du tableau au bloc « Modèle », puis du bloc à l'encadré « Prédiction : Chien ».
- **Animation :** Tableau révélé ligne par ligne (stagger 8 frames, ease-out-expo). Dernière ligne surlignée en surface #1A2E4A. SmartArrow tableau → modèle → prédiction. FormulaCard « Features (X) → Modèle → Label (y) » en bas à droite. Aucun clignotement du point d'interrogation.
- **Texte écran (fr) :** Features : Taille, Poids | Label : Chien ou Chat | Nouvel animal : 105, 140
- **Termes :** Features, Label, Données d'entraînement
- **Faits utilisés :** F02, F03, F06, F07
- **Voiceover (95 mots) :** Regardons la structure des données. En classification, chaque exemple a des features, ici la taille et le poids, et un label, la classe : chien ou chat. Le modèle apprend la relation entre ces features et ce label. Une fois entraîné, on lui présente un nouvel animal : taille 105, poids 140. Il prédit : chien. Les features sont vos variables d'entrée, le label est votre cible. En régression, le label ne sera plus une classe mais un nombre continu, comme un prix en euros. Tout l'entraînement consiste à relier les features à cette cible.
- **Rationale :** Tableau features/labels puis prédiction — Remotion Table + FormulaCard pour rendre la structure des données lisible

### S06 — Classification supervisée : la droite séparatrice (process · manim · 157.0–198.0 s · 2:37→3:18 · chapitre C2)

- **Visuel :** Plan 2D Manim, axes Taille (x) et Poids (y) gradués et nommés. Points bleus pour les chats, points orange pour les chiens, disposés en deux nuages. Une droite de séparation se trace progressivement et partage le plan en deux régions teintées légèrement (bleu pâle à gauche, orange pâle à droite). Le nouvel animal (Taille 105, Poids 140) apparaît en point blanc cerclé, tombe dans la région orange ; Circumscribe orange, puis étiquette « Prédiction : Chien ». Mention discrète sous l'axe : « frontière apprise ».
- **Animation :** Basé sur engines/manim/templates/diagram_scene.py. Création des axes, puis LaggedStart des points par classe. La droite est tracée par Create (animation linéaire, pas de rebond). Remplissage des deux régions en fondu à 60 %. Circumscribe sur le nouveau point, pause de 0,5 s après le tracé de la frontière.
- **Texte écran (fr) :** Une droite sépare chats et chiens | (105, 140) → Chien
- **Termes :** Classification, Frontière de décision, Features
- **Faits utilisés :** F02, F03, F06, F07
- **Voiceover (99 mots) :** Voyons la classification en action. Chaque point est un animal : bleus pour les chats, orange pour les chiens, avec deux features, la taille et le poids. Le modèle apprend une frontière de décision, ici une droite qui sépare le plan en deux régions. Notre nouvel animal, taille 105, poids 140, tombe du côté orange. Prédiction : chien. Selon l'algorithme, cette frontière peut être plus complexe, courbe ou même discontinue ; l'essentiel est qu'elle partage l'espace des features. Plus le nouvel animal est proche des chiens, plus la prédiction paraît naturelle, mais c'est bien la frontière apprise qui décide.
- **Rationale :** Frontière de décision en droite séparatrice (conforme à la source p.13-14) avec nouveau cas projeté — Manim pour la précision géométrique

### S07 — Régression linéaire : prédire un prix continu (process · manim · 198.0–241.5 s · 3:18→4:02 · chapitre C2)

- **Visuel :** Plan 2D Manim : axes Surface en m² (x) et Prix en euros (y). Six points du nuage issus du document (dont 100 m² → 252 000 € et 110 m² → 300 000 €) apparaissent en blanc. Une droite de meilleure adéquation se trace, avec les écarts verticaux (résidus) en pointillés fins vers la droite. Aucune équation chiffrée n'est affichée : seule l'annotation « pente = prix par m² supplémentaire ». Puis une maison de 105 m² est projetée verticalement sur la droite, et une ligne horizontale mène à l'axe des prix : « ≈ 288 000 € ».
- **Animation :** Basé sur engines/manim/templates/formula_scene.py. Scatter en LaggedStart, droite en Create (ease-out-expo), résidus en stagger court. Pas d'écriture d'équation numérique. Projection : ligne verticale puis horizontale animées, étiquette finale en fondu. Pause de 0,5 s après l'apparition de 288 000 €.
- **Texte écran (fr) :** 100 m² → 252 000 € | 105 m² → ≈ 288 000 €
- **Termes :** Régression, Droite de régression, Pente
- **Faits utilisés :** F04, F09, F10
- **Voiceover (105 mots) :** Passons à la régression. Ici, la sortie est un prix, une valeur continue, et l'entrée est la surface en mètres carrés. Dans l'exemple du document, une maison de 100 m² vaut 252 000 euros. Le nuage de points montre la relation : plus la surface augmente, plus le prix monte. La droite de meilleure adéquation résume cette tendance et minimise l'écart avec les points observés. Sa pente représente le prix par mètre carré supplémentaire. Pour une nouvelle maison de 105 m², on lit sur la droite environ 288 000 euros. La sortie est un nombre, pas une classe : voilà la différence avec la classification.
- **Rationale :** Régression linéaire sourcée (100 m² → 252 k€, 105 m² → 288 k€) — Manim pour la droite, les résidus et la projection

### S08 — Apprentissage non-supervisé : regroupement (clustering) (concept · remotion · 241.5–276.0 s · 4:02→4:36 · chapitre C3)

- **Visuel :** Points gris neutres dispersés sur fond navy, sans aucune étiquette de classe. Par attraction progressive, ils se rassemblent en deux îlots colorés distincts, cerclés de deux ellipses translucides légendées « Cluster 1 » et « Cluster 2 ». Titre en haut : « Clustering : découvrir une structure sans étiquettes ». En bas, chips de texte : K-means, DBSCAN, clustering hiérarchique. Aucune frontière droite affichée.
- **Animation :** Simulation de particules avec forces d'attraction : convergence en 3 s (ease-out-expo). Passage du gris aux couleurs de cluster en fondu progressif. Chips d'algorithmes en stagger 6 frames. LowerThird « Pas d'étiquettes → découverte autonome ». Aucun glow.
- **Texte écran (fr) :** Clustering : des groupes se forment sans étiquettes
- **Termes :** Apprentissage Non-Supervisé, Clustering, Cluster
- **Faits utilisés :** —
- **Voiceover (83 mots) :** L'apprentissage non-supervisé, c'est l'exploration sans carte. Au départ, des points sans étiquette. L'algorithme, K-means, DBSCAN ou clustering hiérarchique, découvre seul des regroupements naturels : des clusters. Ces groupes révèlent une structure que personne n'avait fournie. C'est utile pour segmenter des clients, repérer des anomalies ou compresser des images, et pour préparer un modèle supervisé. Un cluster n'est pas une vérité imposée : c'est un regroupement que les données suggèrent. Deux algorithmes différents peuvent d'ailleurs proposer des découpages légèrement différents sur les mêmes points.
- **Rationale :** Clusters émergents sans étiquettes — Remotion pour la simulation de particules et les chips d'algorithmes

### S09 — Visualisation : frontière de décision et clusters (diagram · remotion · 276.0–317.5 s · 4:36→5:18 · chapitre C3)

- **Visuel :** Deux panneaux côte à côte (ComparisonSplit), mêmes axes Taille et Poids dans les deux. Panneau gauche « Supervisé » : deux régions teintées séparées par une droite, points chats et chiens, légende « Régions de prédiction ». Panneau droit « Non-supervisé » : mêmes points sans couleur de classe, deux ellipses de clusters, légende « Groupes découverts ». Une flèche fine entre les deux panneaux porte le texte « Même données, questions différentes ». LowerThird : « Frontière explicite | Structure découverte ».
- **Animation :** ComparisonSplit 2 panneaux, entrée en wipe léger. Panneau gauche : la droite se trace en Create ; panneau droit : ellipses en fondu. Chips de légende en stagger 6 frames. LowerThird synchronisé au dernier tiers du voiceover. Easing ease-out-expo uniquement.
- **Texte écran (fr) :** Supervisé : frontière explicite | Non-supervisé : clusters découverts
- **Termes :** Frontière de décision, Cluster, Classification, Apprentissage Non-Supervisé
- **Faits utilisés :** F02, F03
- **Voiceover (100 mots) :** Comparons les deux visuels. À gauche, la classification supervisée : les deux features, taille et poids, des chats et des chiens, et une frontière explicite qui sépare leurs régions. À droite, le non-supervisé : mêmes axes, mêmes points sans couleur de classe, mais des clusters qui émergent de la densité. Les questions diffèrent : quelle classe pour ce point, ou quels groupes naturels existent dans ces données ? Savoir lire les deux représentations, avec des axes nommés, une frontière explicite ou des clusters implicites, te servira pour toute la série. Avant de coder, sache quelle question ton graphique doit répondre.
- **Rationale :** Lecture comparée frontière explicite vs clusters implicites sur les mêmes axes — Remotion ComparisonSplit

### S10 — Boucle agent-environnement (RL) (process · manim · 317.5–359.0 s · 5:18→5:59 · chapitre C4)

- **Visuel :** Diagramme en boucle Manim sur fond navy. Nœud Agent à gauche (carré orange #FF6B2B, texte « Agent »), nœud Action en haut, nœud Environnement à droite (carré surface #1A2E4A, texte « Environnement »), nœud État en bas. Flèche Agent → Action, flèche Action → Environnement, flèche Environnement → État, flèche État → Agent, formant un cycle fermé. Depuis le nœud Environnement, une flèche orange en pointillé revient vers l'Agent et porte le badge « Récompense +1 / −1 ». Au centre, une petite grille de labyrinthe avec un pion, pour illustrer l'état.
- **Animation :** Basé sur engines/manim/templates/diagram_scene.py. Les quatre nœuds apparaissent en LaggedStart, puis les flèches du cycle sont tracées une à une (Create, ease-out-expo). Le badge Récompense apparaît en dernier, avec +1 en vert et −1 en rouge clignotés une seule fois. Pause de 0,5 s sur le badge. Aucun compteur, aucune formule.
- **Texte écran (fr) :** Agent → Action → Environnement → État | Récompense +1 / −1
- **Termes :** Apprentissage par Renforcement, Agent, Environnement, État, Action, Récompense
- **Faits utilisés :** F05
- **Voiceover (100 mots) :** L'apprentissage par renforcement repose sur une boucle à cinq éléments. L'agent est celui qui décide. L'environnement est le monde avec lequel il interagit. À chaque instant, l'agent perçoit un état, par exemple sa position dans un labyrinthe. Il choisit alors une action : avancer, tourner à gauche, tourner à droite. L'environnement réagit, met à jour l'état et renvoie une récompense : plus un si l'action rapproche du but, moins un sinon. L'agent recommence et ajuste ses choix selon les conséquences de ses actions. C'est l'apprentissage par essais et erreurs : personne ne lui fournit la bonne action, il la découvre.
- **Rationale :** Boucle à cinq composants (source p.18) animée séquentiellement — Manim pour le cycle fléché et le retour de récompense

### S11 — Quiz : Vérification des acquis (quiz · remotion · 359.0–392.5 s · 5:59→6:32)

- **Visuel :** QuizCard Remotion sur fond navy. Question centrale en blanc : « Un modèle prédit le prix d'une maison selon sa surface. Quel type d'apprentissage ? ». Trois options en cartes : A) Classification, B) Régression, C) Renforcement. Un anneau de compte à rebours de 15 s se vide autour de la question. Après la pause, la carte B reçoit un liseré vert et l'encadré d'explication « Prix = valeur continue → Régression » apparaît en bas.
- **Animation :** QuizCard : question en KineticText, options en stagger 8 frames. Anneau de timer animé (stroke-dashoffset). Pause de 3 s avant révélation. Bonne réponse soulignée en vert, sans glow. Explication en fondu. LowerThird « Régression : sortie continue ».
- **Texte écran (fr) :** Prix maison → ? A) Classification B) Régression C) Renforcement
- **Termes :** Régression, Classification, Apprentissage par Renforcement
- **Faits utilisés :** F04
- **Voiceover (80 mots) :** Petit test. Un modèle prédit le prix d'une maison selon sa surface : quel type d'apprentissage ? Classification, régression ou renforcement ? Réfléchis. Trois, deux, un. C'est la régression : le prix est un nombre continu, pas une classe. En classification, on prédit une étiquette discrète. En renforcement, il y a interaction avec un environnement et récompense. Ce réflexe, regarder la nature de la sortie attendue, est le premier geste à acquérir : classe, valeur continue, ou décisions successives récompensées.
- **Rationale :** Quiz unique avant synthèse — Remotion QuizCard avec timer et feedback couleur, sans glow

### S12 — Synthèse : carte récapitulative des 3 types (summary · remotion · 392.5–429.5 s · 6:32→7:10)

- **Visuel :** SummaryMap à trois colonnes. Colonne 1 Supervisé : ligne Entrée « features + labels (taille, poids) », ligne Sortie « classe ou prix », ligne Usage « prédire ». Colonne 2 Non-Supervisé : Entrée « features seules », Sortie « clusters », Usage « explorer ». Colonne 3 Renforcement : Entrée « état », Sortie « action », Usage « décider par essais », avec un petit pictogramme Agent ↔ Environnement et la mention « récompense » sur la flèche de retour. Bandeau final en bas : « 3 portes, 1 objectif : apprendre des régularités ».
- **Animation :** SummaryMap 3 colonnes en stagger 10 frames. Chaque carte révèle ses trois lignes en KineticText. Le pictogramme Agent ↔ Environnement se dessine en dernier (SmartArrow). Bandeau final en fondu. Pas de zoom supérieur à 110 %.
- **Texte écran (fr) :** Supervisé : X + y | Non-supervisé : X → clusters | RL : agent ↔ environnement
- **Termes :** Apprentissage Supervisé, Apprentissage Non-Supervisé, Apprentissage par Renforcement, Features, Label, Cluster, Agent, Environnement, État, Action, Récompense
- **Faits utilisés :** F01, F02, F03, F04, F05
- **Voiceover (89 mots) :** Récapitulons. Supervisé : des features comme la taille et le poids, des labels, et une sortie qui peut être une classe, chien ou chat, ou un prix. Non-supervisé : seulement des features, et des clusters découverts sans étiquettes. Renforcement : un agent et un environnement qui échangent état, action et récompense jusqu'à la bonne stratégie. Trois approches, trois types de données, trois usages, un même cœur : tirer des régularités des données pour généraliser. La suite aborde les algorithmes concrets : régression, classification, clustering et réseaux de neurones profonds.
- **Rationale :** Synthèse comparative 3 colonnes avec boucle RL Agent ↔ Environnement — Remotion SummaryMap

### S13 — Outro : EndCard (outro · remotion · 429.5–452.5 s · 7:10→7:32)

- **Visuel :** EndCard Remotion : logotype EDUAI Learning centré, bouton « S'abonner » qui monte en fondu, puis carte « La suite : les algorithmes concrets » avec trois puces (régression, classification, clustering). Fond navy #0D1B2A, accents orange #FF6B2B, pas de glow. Dernière ligne à l'écran : « Partage la vidéo avec ta section ».
- **Animation :** EndCard : logotype en fondu, bouton S'abonner slide-up à 30 frames, carte suivante à 60 frames, easing ease-out-expo. Fondu de sortie sur 1 s. Aucune pulsation lumineuse.
- **Texte écran (fr) :** Abonnez-vous — la suite : les algorithmes concrets
- **Termes :** —
- **Faits utilisés :** —
- **Voiceover (54 mots) :** C'est la fin de ce premier module. Abonne-toi à EDUAI Learning et partage la vidéo avec ta section. La suite aborde les algorithmes concrets : régression, classification, clustering, réseaux de neurones. Garde une question en tête : face à un nouvel exemple, de quel côté de la frontière le modèle va-t-il le placer ?
- **Rationale :** Outro standard de chaîne — Remotion EndCard avec abonnement et teasing du module suivant (sans année ni numéro inventés)

