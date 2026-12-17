# Script de voix off — Les fondations du machine learning

- **Leçon :** `les-fondations-du-machine-learning`
- **Langue :** fr (LTR) — implémentation fr-FR neutre, débit enseignant
- **Durée totale :** 7:32 — 452.5 s — 1084 mots, 13 scènes
- **Vitesse cible :** 150 mots/minute (français)
- **Ton :** enseignant confiant et calme — ni publicitaire, ni hésitant. Chaque phrase porte une information.
- **À éviter :** ouvrir par « Dans cette vidéo, nous allons apprendre… » ou « Bienvenue dans… » (sauf le générique S01, qui reste une formule de série courte) ; « explorons ensemble », « il est intéressant de noter », « bien sûr », « comme vous le savez ».
- **Pauses :** [pause courte] = 0,5 s ; [pause] = 1 s. Ne pas accélérer après une pause.

---

## S01 — Ouverture — Les fondations du machine learning | de 0:00 à 0:14 | 33 mots

> Bienvenue dans la série Apprentissage automatique avec Python. Premier module : les fondations du machine learning. Comment une machine peut-elle apprendre sans qu'on lui dicte chaque réponse ? C'est notre point de départ.

**Note de performance :** Ton d'ouverture posé, débit régulier. Pause courte après « Premier module ».

## S02 — Hook : une machine peut-elle apprendre seule ? | de 0:14 à 0:46 | 74 mots

> Une voiture peut-elle apprendre à freiner seule ? Comment un assistant répond-il sans qu'on code chaque phrase ? La réponse tient en deux mots : machine learning. En 1959, Arthur Samuel fait déjà apprendre à un programme le jeu de dames. La machine n'exécute plus seulement des règles : elle tire des régularités de ses exemples. Dans cette vidéo, vous posez les fondations : les trois grandes familles, puis la classification et la régression.

**Note de performance :** Curiosité réelle dans les deux questions, puis assurance sur « machine learning ». Pause courte avant « En 1959 ».

## S03 — Objectifs de la leçon | de 0:46 à 1:22 | 87 mots

> Dans cette leçon, vous saurez distinguer les trois grandes familles d'apprentissage. Vous expliquerez la classification avec l'exemple chien contre chat, puis la régression avec le prix d'une maison selon sa surface. Vous identifierez les composants de la boucle agent-environnement : agent, environnement, état, action, récompense. Enfin, vous interpréterez une frontière de décision et des clusters sur un graphique 2D. À la fin, vous saurez poser la bonne question selon vos données : des exemples corrigés, des données sans étiquette, ou un système qui décide par étapes ?

**Note de performance :** Énumération nette, une respiration courte entre chaque objectif. Monter d'un demi-ton sur la question finale.

## S04 — Comparaison des 3 paradigmes | de 1:22 à 1:58 | 85 mots

> Trois grandes familles. L'apprentissage supervisé ressemble à un élève avec un professeur : on fournit les bonnes réponses, les labels, pour qu'il apprenne à prédire. L'apprentissage non-supervisé est un explorateur sans carte : il reçoit seulement les features, et découvre seul des groupes, des clusters. L'apprentissage par renforcement est un joueur : un agent agit sur un environnement et reçoit une récompense, positive ou négative. Avec des étiquettes, on prédit ; sans étiquettes, on découvre ; avec des récompenses, on apprend par essais et erreurs.

**Note de performance :** Trois blocs distincts : marquer un temps après chaque paradigme. La dernière phrase (étiquettes / clusters / récompenses) est le point de mémorisation : ralentir.

## S05 — Données d'entraînement : Features et Labels | de 1:58 à 2:37 | 95 mots

> Regardons la structure des données. En classification, chaque exemple a des features, ici la taille et le poids, et un label, la classe : chien ou chat. Le modèle apprend la relation entre ces features et ce label. Une fois entraîné, on lui présente un nouvel animal : taille 105, poids 140. Il prédit : chien. Les features sont vos variables d'entrée, le label est votre cible. En régression, le label ne sera plus une classe mais un nombre continu, comme un prix en euros. Tout l'entraînement consiste à relier les features à cette cible.

**Note de performance :** Débit calme et explicatif, pause courte avant « Il prédit : chien ». Ne pas lire les chiffres de façon mécanique : 105 et 140 sont des données, pas une liste.

## S06 — Classification supervisée : la droite séparatrice | de 2:37 à 3:18 | 99 mots

> Voyons la classification en action. Chaque point est un animal : bleus pour les chats, orange pour les chiens, avec deux features, la taille et le poids. Le modèle apprend une frontière de décision, ici une droite qui sépare le plan en deux régions. Notre nouvel animal, taille 105, poids 140, tombe du côté orange. Prédiction : chien. Selon l'algorithme, cette frontière peut être plus complexe, courbe ou même discontinue ; l'essentiel est qu'elle partage l'espace des features. Plus le nouvel animal est proche des chiens, plus la prédiction paraît naturelle, mais c'est bien la frontière apprise qui décide.

**Note de performance :** Insister sur « une droite qui sépare le plan en deux régions ». Pause d'une demi-seconde avant « Prédiction : chien ». La nuance finale se dit plus bas, comme une remarque, pas comme un ajout.

## S07 — Régression linéaire : prédire un prix continu | de 3:18 à 4:02 | 105 mots

> Passons à la régression. Ici, la sortie est un prix, une valeur continue, et l'entrée est la surface en mètres carrés. Dans l'exemple du document, une maison de 100 m² vaut 252 000 euros. Le nuage de points montre la relation : plus la surface augmente, plus le prix monte. La droite de meilleure adéquation résume cette tendance et minimise l'écart avec les points observés. Sa pente représente le prix par mètre carré supplémentaire. Pour une nouvelle maison de 105 m², on lit sur la droite environ 288 000 euros. La sortie est un nombre, pas une classe : voilà la différence avec la classification.

**Note de performance :** Rythme posé. Marquer les deux prix (252 000, 288 000) sans emphase publicitaire. Pause courte avant « Sa pente représente » et avant la conclusion « un nombre, pas une classe ».

## S08 — Apprentissage non-supervisé : regroupement (clustering) | de 4:02 à 4:36 | 83 mots

> L'apprentissage non-supervisé, c'est l'exploration sans carte. Au départ, des points sans étiquette. L'algorithme, K-means, DBSCAN ou clustering hiérarchique, découvre seul des regroupements naturels : des clusters. Ces groupes révèlent une structure que personne n'avait fournie. C'est utile pour segmenter des clients, repérer des anomalies ou compresser des images, et pour préparer un modèle supervisé. Un cluster n'est pas une vérité imposée : c'est un regroupement que les données suggèrent. Deux algorithmes différents peuvent d'ailleurs proposer des découpages légèrement différents sur les mêmes points.

**Note de performance :** Ton d'exploration, plus libre. Pause courte après « des clusters ». La phrase « Un cluster n'est pas une vérité imposée » se dit lentement.

## S09 — Visualisation : frontière de décision et clusters | de 4:36 à 5:18 | 100 mots

> Comparons les deux visuels. À gauche, la classification supervisée : les deux features, taille et poids, des chats et des chiens, et une frontière explicite qui sépare leurs régions. À droite, le non-supervisé : mêmes axes, mêmes points sans couleur de classe, mais des clusters qui émergent de la densité. Les questions diffèrent : quelle classe pour ce point, ou quels groupes naturels existent dans ces données ? Savoir lire les deux représentations, avec des axes nommés, une frontière explicite ou des clusters implicites, te servira pour toute la série. Avant de coder, sache quelle question ton graphique doit répondre.

**Note de performance :** Comparaison appuyée : « à gauche » / « à droite » bien détachés. Pause courte avant la question rhétorique sur les deux types de questions.

## S10 — Boucle agent-environnement (RL) | de 5:18 à 5:59 | 100 mots

> L'apprentissage par renforcement repose sur une boucle à cinq éléments. L'agent est celui qui décide. L'environnement est le monde avec lequel il interagit. À chaque instant, l'agent perçoit un état, par exemple sa position dans un labyrinthe. Il choisit alors une action : avancer, tourner à gauche, tourner à droite. L'environnement réagit, met à jour l'état et renvoie une récompense : plus un si l'action rapproche du but, moins un sinon. L'agent recommence et ajuste ses choix selon les conséquences de ses actions. C'est l'apprentissage par essais et erreurs : personne ne lui fournit la bonne action, il la découvre.

**Note de performance :** Lecture en boucle : chaque élément (agent, environnement, état, action) est détaché. Pause courte après « récompense » puis sur « plus un / moins un ». Fin plus lente sur « il la découvre ».

## S11 — Quiz : Vérification des acquis | de 5:59 à 6:32 | 80 mots

> Petit test. Un modèle prédit le prix d'une maison selon sa surface : quel type d'apprentissage ? Classification, régression ou renforcement ? Réfléchis. Trois, deux, un. C'est la régression : le prix est un nombre continu, pas une classe. En classification, on prédit une étiquette discrète. En renforcement, il y a interaction avec un environnement et récompense. Ce réflexe, regarder la nature de la sortie attendue, est le premier geste à acquérir : classe, valeur continue, ou décisions successives récompensées.

**Note de performance :** Ton de test, léger. Laisser un vrai silence après « réfléchis » (compte à rebours). Révéler « C'est la régression » avec netteté, sans triomphalisme.

## S12 — Synthèse : carte récapitulative des 3 types | de 6:32 à 7:10 | 89 mots

> Récapitulons. Supervisé : des features comme la taille et le poids, des labels, et une sortie qui peut être une classe, chien ou chat, ou un prix. Non-supervisé : seulement des features, et des clusters découverts sans étiquettes. Renforcement : un agent et un environnement qui échangent état, action et récompense jusqu'à la bonne stratégie. Trois approches, trois types de données, trois usages, un même cœur : tirer des régularités des données pour généraliser. La suite aborde les algorithmes concrets : régression, classification, clustering et réseaux de neurones profonds.

**Note de performance :** Ton de synthèse, régulier, trois blocs bien séparés. La phrase « un même cœur » est la clé : pause courte avant et après.

## S13 — Outro : EndCard | de 7:10 à 7:32 | 54 mots

> C'est la fin de ce premier module. Abonne-toi à EDUAI Learning et partage la vidéo avec ta section. La suite aborde les algorithmes concrets : régression, classification, clustering, réseaux de neurones. Garde une question en tête : face à un nouvel exemple, de quel côté de la frontière le modèle va-t-il le placer ?

**Note de performance :** Ton chaleureux et direct, sans emphase commerciale. Fin descendante sur la question ouverte.

---

## Après l'enregistrement

- [ ] Écoute intégrale : pas de souffle, pas de mots avalés, pas de fins de phrase mangées.
- [ ] Un fichier par scène `Sxx.wav` (plus simple pour la synchronisation) ou un fichier unique `voiceover.wav` avec les minutages ci-dessus.
- [ ] Nomme les prises ratées `Sxx_take2.wav` sans écraser la bonne.
- [ ] Lance `/render` : le mixage et la synchronisation sont automatiques.
