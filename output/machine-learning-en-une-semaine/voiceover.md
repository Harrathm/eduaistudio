# Screencast du commentaire vocal — Apprendre le Machine Learning en une semaine

- **Leçon** : machine-learning-en-une-semaine
- **Langue** : français (fr) — LTR, alignement gauche/centré
- **Durée totale** : 7 min 08 s (428,5 s) — 1 016 mots
- **Vitesse de lecture visée** : 150 mots/minute (français)
- **Ton** : formateur confiant et calme — pas publicitaire, pas monocorde
- **Format** : un fichier par scène (`Sxx.wav`) ou un seul fichier avec les respect des temps

## Consignes générales d'enregistrement

1. Enregistrez dans une pièce silencieuse, micro à 15–20 cm de la bouche, légèrement de côté.
2. Chaque scène est un bloc indépendamment chronométré. Respectez le temps de début et la durée indiqués.
3. `[Courte pause]` = un demi-seconde de silence. `[Pause]` = une seconde pleine. Ne vous précipitez pas après.
4. Les termes scientifiques se prononcent distinctement : « machine learning », « régression », « clustering », « K-Means », « Q-learning », « deep learning », « LLM », « transformer ». Le symbole η se dit « éta ».
5. La dernière phrase de chaque scène baisse légèrement en intonation (fin d'idée).

---

## S01 — Hook — Apprendre le ML en une semaine | début 0 s | durée 10 s | 21 mots

> Et si vous pouviez maîtriser le machine learning en sept jours ? Sept chapitres, un par jour, et tout commence maintenant.

**Note de performance** : ton curieux et direct, comme une question lancée au spectateur.

---

## S02 — Objectifs de la semaine | début 10 s | durée 16,5 s | 38 mots

> Dans cette vidéo, vous distinguerez le machine learning de l'intelligence artificielle et de la programmation classique. Vous différencierez régression, classification et clustering. Vous comprendrez le deep learning et l'IA générative. Sept jours pour passer de débutant à autonome.

**Note de performance** : posé, énumératif, objectif clair.

---

## S03 — Jour 1 — Qu'est-ce que le machine learning ? | début 26,5 s | durée 36 s | 86 mots

> Le machine learning est une branche de l'intelligence artificielle qui permet à une machine d'apprendre à partir des données, sans être programmée instruction par instruction. Contrairement à la programmation classique, où l'on écrit chaque règle, ici le modèle découvre lui-même les motifs dans les données. En 1959, Arthur Samuel créa le premier programme de dames capable d'apprendre sans stratégie programmée. Cette date marque la naissance de l'apprentissage automatique moderne, bien avant les ordinateurs actuels. Le livre s'organise en sept chapitres, un par jour, sur une semaine.

**Note de performance** : explicatif, calme ; marquez une légère pause après « En 1959 ».

---

## S04 — Jour 1 — Les trois branches | début 62,5 s | durée 36,5 s | 87 mots

> Il existe trois grandes méthodes d'apprentissage en machine learning : supervisé, non supervisé et par renforcement. Le supervisé apprend avec des exemples déjà étiquetés. Le non supervisé regroupe des données similaires sans étiquette de vérité terrain. Le renforcement apprend par essais et erreurs, guidé par des récompenses. Aucune ne domine : chacune excelle selon la donnée à traiter. Chaque méthode répond à un type de problème différent, du prix d'une maison à la détection d'une fraude. Plus de cent cinquante mille abonnés suivent la chaîne Machine Learnia.

**Note de performance** : énumérez nettement les trois méthodes ; petit accent sur « cent cinquante mille ».

---

## S05 — Jour 2 — Régression linéaire f(x) = wx + b | début 99 s | durée 33 s | 79 mots

> La régression prédit une quantité continue, comme le prix d'une maison ou la durée d'un trajet. Le modèle s'écrit f(x) = wx + b, où w est l'inclinaison de la droite et b son ordonnée à l'origine. L'entrée s'appelle X, la caractéristique, et la sortie y, l'étiquette à prédire. w et b sont les paramètres que l'entraînement ajuste pour coller à la réalité. Le modèle relie les données d'entrée X à la sortie y par une relation mathématique apprise.

**Note de performance** : lisez « f(x) = wx + b » lentement et distinctement ; « w » se dit « double-vé », « b » se dit « bé ».

---

## S06 — Jour 2 — La descente de gradient | début 132 s | durée 30 s | 71 mots

> La fonction coût, ou Loss, mesure l'erreur moyenne au carré entre la prédiction et la valeur attendue sur m points. La descente de gradient minimise cette erreur en avançant pas à pas dans la pente descendante. Chaque pas réduit légèrement l'erreur, jusqu'à atteindre le fond de la courbe. Dans l'exemple du livre, la vitesse d'apprentissage η vaut 1. C'est un randonneur dans le brouillard qui rejoint le fond de la vallée.

**Note de performance** : « Loss » se dit à l'anglaise. η se dit « éta ». Image du randonneur, ton porteur.

---

## S07 — Jour 3 — Classification et le plus proche voisin | début 162 s | durée 35 s | 84 mots

> La classification prédit une classe discrète, par exemple spam ou non-spam, chat ou chien, malade ou sain. Le plus proche voisin regarde les k voisins les plus proches d'un nouveau point. Dans l'exemple du livre, k vaut 3 voisins pour voter la classe majoritaire. Le modèle attribue au point la classe la plus fréquente parmi ses voisins. Le vote des voisins décide de la classe, sans équation complexe à résoudre. C'est simple, visuel, et efficace pour reconnaître des images ou filtrer des e-mails indésirables.

**Note de performance** : « k » se dit « ka ». Enumération rapide des exemples (spam/non-spam…).

---

## S08 — Jour 4 — Clustering K-Means et méthode du coude | début 197 s | durée 34 s | 81 mots

> Le clustering regroupe des données similaires sans classe prédéfinie, sans étiquette de vérité terrain. L'algorithme K-Means place des centroïdes qui attirent les points voisins, puis se déplacent au centre de leur groupe jusqu'à se stabiliser. Chaque centre attire ses points comme un aimant, puis se recentre sur la moyenne du groupe. La méthode du coude choisit le nombre optimal de clusters. Dans l'exemple du livre, la méthode du coude identifie K égal à 4 clusters optimaux pour le jeu de données.

**Note de performance** : « K-Means » et « K égal à 4 » prononcés nettement.

---

## S09 — Jour 5 — Détection d'anomalies (LOF) | début 231 s | durée 35,5 s | 85 mots

> La détection d'anomalies repère les points très différents de la majorité, comme une fraude bancaire ou une bouteille défectueuse sur une chaîne de production. C'est de l'apprentissage non supervisé, car il n'y a pas d'étiquette de vérité terrain. La méthode Local Outlier Factor, ou LOF, mesure l'isolement de chaque point. Un score d'isolement élevé indique qu'un point ne ressemble à aucun voisin proche. Un point isolé loin du nuage de données est signalé comme anomalie, utile pour détecter la fraude ou le défaut de fabrication.

**Note de performance** : « Local Outlier Factor » et « LOF » distincts ; ton d'alerte sur « fraude » et « défaut ».

---

## S10 — Jour 6 — Apprentissage par renforcement (Q-learning) | début 266,5 s | durée 39 s | 94 mots

> L'agent apprend par essais et erreurs dans un environnement, guidé par des récompenses positives ou négatives plutôt que par des exemples étiquetés. Dans l'exemple Q-learning, un vaisseau spatial s'entraîne sur mille épisodes, chacun limité à mille pas maximum. Le facteur de dévalorisation γ vaut 0,99 et le taux d'apprentissage α vaut 0,1. L'agent reçoit une récompense positive quand il se rapproche de la sortie et négative à chaque déplacement, apprenant ainsi le chemin le plus court vers la sortie du labyrinthe. Le vaisseau explore, échoue, réussit, et affine sa stratégie à chaque nouvel épisode.

**Note de performance** : γ se dit « gamma », α se dit « alpha ». « 0,99 » et « 0,1 » lus chiffre par chiffre. Rythme de boucle (essai → erreur → récompense).

---

## S11 — Jour 7 — Deep learning et réseaux de neurones | début 305,5 s | durée 29,5 s | 70 mots

> Le deep learning repose sur les réseaux de neurones artificiels, formés par la rétropropagation qui ajuste les paramètres couche après couche. Plusieurs couches de neurones transforment l'entrée en une prédiction de plus en plus fine. L'architecture transformer a été inventée en 2017 par Google. Elle transforme une phrase en vecteurs de sens et reconstruit le texte mot après mot grâce au mécanisme d'attention, qui met en lumière les mots importants.

**Note de performance** : « 2017 » nettement ; « rétropropagation » et « attention » articulés.

---

## S12 — Jour 7 — LLM et IA générative | début 335 s | durée 30,5 s | 73 mots

> Les grands modèles de langage, ou LLM, produisent du langage naturel en prédisant le mot suivant. ChatGPT est sorti en novembre 2022, marquant un tournant pour l'IA générative. La série deep learning de l'auteur a dépassé le million de vues. Ces modèles écrivent, traduisent et codent, mais ils calculent des probabilités, ils ne comprennent pas comme un humain. Un LLM ne raisonne pas vraiment : il choisit statistiquement le mot le plus probable.

**Note de performance** : « novembre 2022 » et « le million de vues » marqués ; fin nuancée (« probabilités », « pas comme un humain »).

---

## S13 — Quiz récapitulatif | début 365,5 s | durée 14,5 s | 33 mots

> Question rapide : quel algorithme regroupe des données similaires sans étiquette de vérité terrain ? A, K-Means. B, régression linéaire. C, Q-learning. La bonne réponse est A : K-Means, le clustering non supervisé.

**Note de performance** : laissez un silence après la question avant de donner la réponse (le spectateur réfléchit).

---

## S14 — Résumé — les 7 jours en une carte | début 380 s | durée 36,5 s | 88 mots

> Récapitulons cette semaine. Jour un : fondations et trois branches du machine learning. Jour deux : régression linéaire et descente de gradient. Jour trois : classification et le plus proche voisin. Jour quatre : clustering K-Means et la méthode du coude. Jour cinq : détection d'anomalies avec LOF. Jour six : apprentissage par renforcement et Q-learning. Jour sept : deep learning, réseaux de neurones et IA générative. Chaque jour a son outil, et vous savez maintenant lequel choisir selon le problème. Vous avez maintenant les clés pour commencer.

**Note de performance** : énumération des sept jours avec un temps de respiration entre chaque.

---

## S15 — Conclusion et appel à l'action | début 416,5 s | durée 12 s | 26 mots

> Merci d'avoir suivi ce cours d'une semaine. Abonnez-vous, likez et partagez cette vidéo avec celles et ceux qui veulent comprendre le machine learning. À bientôt !

**Note de performance** : chaleureux, appel à l'action clair, fin nette.

---

## Après l'enregistrement

- [ ] Écoutez l'ensemble : aucun souffle, aucun mot coupé, aucune fin de phrase avalée.
- [ ] Placez le(s) fichier(s) dans `output/machine-learning-en-une-semaine/voice/` sous le nom `Sxx.wav`.
- [ ] Le render-engineer mixera automatiquement ce son avec la vidéo.
