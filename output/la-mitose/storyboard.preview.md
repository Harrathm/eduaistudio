# Aperçu du sénario — La mitose — division cellulaire indirecte

- **Lesson** : `SVT4SE-MITOSE` — slug `la-mitose`
- **Langue** : français (`voiceoverLanguage: fr`) — narration et textes à l'écran en français intégral
- **Format** : 1920 × 1080, 30 ips, 16:9
- **Durée totale** : 453,0 s (7 min 33 s) — dans la fourchette obligatoire [360, 480]
- **Mots du commentaire** : 1 080 — dans la fourchette français [900, 1 154]
- **Moteurs** : 12 × Remotion, 2 × Manim, 1 × Blender (seule scène 3D autorisée)
- **Statut des scènes** : `pending` (en attente de validation utilisateur avant build)

## Tableau chronologique

| N° | ID | Titre | Type | Moteur | Chapitre | Début | Durée | Fin | Résumé visuel |
|----|----|-------|------|--------|----------|-------|-------|-----|---------------|
| 1 | S01 | Hook : 46 chromosomes par cellule | intro | remotion | — | 0.0 | 11.5 s | 11.5 | Titre animé, compteur arrêté sur « 46 », icône cellule pulsante, barre « 2n = 46 » |
| 2 | S02 | Carte des objectifs du lesson | objectives | remotion | — | 11.5 | 14.0 s | 25.5 | Trois cartes verre (noyau / chromosome / microscope), un par objectif |
| 3 | S03 | Qu'est-ce que la mitose ? | concept | remotion | C1 | 25.5 | 41.5 s | 67.0 | Définition kinetic text, contraste mitose / amitose, cellule qui se scinde en deux |
| 4 | S04 | Conservation du 2n et rôles biologiques | concept | remotion | C1 | 67.0 | 43.5 s | 110.5 | Compteur fixe 2n = 46, trois cartes (croissance / réparation / asexuée), icône chromosome |
| 5 | S05 | Chromosome répliqué en X | 3d | blender | C1 | 110.5 | 37.5 s | 148.0 | Structure en X 3D, centromère central, fibres du fuseau, turntable + dolly-in |
| 6 | S06 | Prophase et métaphase | process | manim | C2 | 148.0 | 44.5 s | 192.5 | Quatre panneaux : condensation, enveloppe nucléaire, alignement plaque équatoriale, attache centromères |
| 7 | S07 | Anaphase et télophase | process | manim | C2 | 192.5 | 44.5 s | 237.0 | Séparation des chromatides vers les pôles, deux noyaux, coupure en deux cellules filles |
| 8 | S08 | Fuseau mitotique et plaque équatoriale | diagram | remotion | C3 | 237.0 | 37.5 s | 274.5 | Microtubules des pôles au centre, chromosomes sur la plaque équatoriale, étiquettes connectées |
| 9 | S09 | Mitose contre amitose | comparison | remotion | C3 | 274.5 | 37.5 s | 312.0 | Écran divisé mitose (droite) / amitose (gauche), pastille « contre » centrale |
| 10 | S10 | Le cycle cellulaire et la phase S | concept | remotion | C4 | 312.0 | 40.0 s | 352.0 | Disque circulaire : interphase majoritaire, tranche mitose mineure, phase S mise en évidence |
| 11 | S11 | Proportions du cycle cellulaire | diagram | remotion | C4 | 352.0 | 27.0 s | 379.0 | Disque du cycle, interphase en grand arc, mitose en tranche fine, callout ADN |
| 12 | S12 | Quiz : quelle formule après la mitose ? | quiz | remotion | — | 379.0 | 26.5 s | 405.5 | Quatre options, bonne réponse 2n = 46 révélée en vert à 12 s |
| 13 | S13 | Carte mentale du résumé | summary | remotion | — | 405.5 | 37.0 s | 442.5 | Nœud central « La mitose », six branches, traits dessinés successivement |
| 14 | S14 | Fin et appel à l'action | outro | remotion | — | 442.5 | 10.5 s | 453.0 | Logo chaîne, carte abonnement, annonce du lesson suivant |

**Total** : 14 scènes — 453,0 s (début S01 = 0.0, fin S14 = 453.0, continuité respectée)

## Répartition par moteur

| Moteur | Nombre de scènes | Durée cumulée |
|--------|-----------------|---------------|
| Remotion | 12 | 371.0 s |
| Manim | 2 | 89.0 s |
| Blender | 1 | 37.5 s |
| **Total** | **14** | **453.0 s** |

- Scènes Blender : 1 seulement (S05) — conforme à la règle « un seul scène 3D par vidéo ».
- Machinerie précise (prophase→télophase) : Manim (S06, S07).
- Titres, objectifs, définitions, diagrammes, comparaison, quiz, résumé, sortie : Remotion.

## Cartes détaillées par scène

### S01 — Hook : 46 chromosomes par cellule (0.0 → 11.5 s)
- **Description visuelle** : Fond laboratoire EDUAI, titre du lesson qui apparaît avec un rebond, puis un grand compteur s'arrête sur « 46 » à côté d'une icône cellule qui pulse ; une barre souligne « 2n = 46 » en bas de l'écran.
- **Commentaire (fr)** : « Saviez-vous que chaque cellule de votre corps porte 46 chromosomes, et que la mitose les conserve à chaque division ? Découvrez le moteur de cette multiplication. » (25 mots)
- **Éléments à l'écran** : « 2n = 46 : chaque cellule garde ses 46 chromosomes » — termes : Chromosome, Mitose.
- **Faits** : F01 (2n = 46).

### S02 — Carte des objectifs du lesson (11.5 → 25.5 s)
- **Description visuelle** : Trois cartes verre avec icônes (noyau, chromosome, microscope) apparaissent l'une après l'autre, chaque carte portant un des objectifs du lesson, avec une barre de progression en bas de l'écran.
- **Commentaire (fr)** : « Dans ce cours, vous apprendrez à définir la mitose, à nommer ses quatre phases, à expliquer la conservation du nombre de chromosomes et à interpréter un schéma de cellule en division. » (31 mots)
- **Éléments à l'écran** : « Objectifs : définir, décrire, interpréter la mitose ».
- **Faits** : —.

### S03 — Qu'est-ce que la mitose ? (25.5 → 67.0 s) — Chapitre C1
- **Description visuelle** : Définition en kinetic text révélée mot par mot, puis un écran comparatif mitose vs amitose avec une seule flèche SmartArrow ; icône cellule qui se scinde en deux cellules identiques.
- **Commentaire (fr)** : « La mitose est une division cellulaire indirecte : une cellule mère se divise en deux cellules filles génétiquement identiques, possédant la même formule chromosomique qu'elle. Ne confondez pas avec l'amitose, division directe et rapide sans étapes précises, qui ne conserve pas toujours l'identité génétique. Rappelez-vous : chromatine et chromosome ne sont pas le même objet. La chromatine est dispersée dans le noyau durant l'interphase ; elle se condense pour devenir chromosome visible pendant la division. Observez au microscope : la mitose se déroule en temps ordonné, chaque événement préparant le suivant. C'est ce programme rigoureux qui distingue la division indirecte de la division directe. » (100 mots)
- **Éléments à l'écran** : « Mitose — division indirecte en 4 phases » — termes : Mitose.
- **Faits** : F02 (4 phases).

### S04 — Conservation du 2n et rôles biologiques (67.0 → 110.5 s) — Chapitre C1
- **Description visuelle** : Un compteur 2n = 46 reste fixé au centre alors que la cellule se divise en deux ; trois cartes apparaissent pour croissance, réparation et reproduction asexuée ; icône chromosome en surimpression discrète.
- **Commentaire (fr)** : « Chez l'être humain, chaque cellule somatique porte 46 chromosomes : la formule diploïde 2n = 46. Après la mitose, chaque cellule fille conserve exactement 2n = 46 chromosomes, identique à la cellule mère. Trois rôles biologiques : la croissance de l'organisme par multiplication cellulaire, la réparation des tissus abîmés comme la peau après une coupure, et la reproduction asexuée de certains organismes unicellulaires. Sans mitose, aucun développement embryonnaire ni cicatrisation n'est possible. Chaque division est donc une copie fidèle : l'identité génétique se transmet intacte de génération cellulaire en génération cellulaire. La fidélité de la mitose garantit que chaque cellule de votre corps porte la même information génétique. » (105 mots)
- **Éléments à l'écran** : « 2n = 46 conservé de la mère à la fille » — termes : Cellule mère, Cellules filles.
- **Faits** : F01.

### S05 — Chromosome répliqué en X (110.5 → 148.0 s) — Chapitre C1 — Blender
- **Description visuelle** : Structure en X en 3D, centromère au centre, deux chromatides sœurs, fibres du fuseau mitotique qui s'y accrochent ; caméra qui tourne doucement autour et zoome vers le centromère.
- **Commentaire (fr)** : « Avant toute division, durant la phase S de l'interphase, l'ADN se réplique. Chaque chromosome se compose alors de deux chromatides sœurs, reliées entre elles par le centromère : la célèbre structure en X que l'on observe au microscope. Le centromère est aussi le point d'accroche des fibres du fuseau mitotique, qui sépareront plus tard les chromatides sœurs vers les deux pôles de la cellule. Cette condensation rend le matériel génétique maniable et ségrégable sans erreur. Prêt à être distribué également aux deux cellules filles. Le centromère relie les deux chromatides sœurs. » (90 mots)
- **Éléments à l'écran** : « Chromosome répliqué : 2 chromatides sœurs au centromère » — termes : Chromatide, Centromère.
- **Faits** : F03.
- **Moteur** : Blender (génétique.py#chromosome_replique_X) — seule scène 3D du vidéo.

### S06 — Prophase et métaphase (148.0 → 192.5 s) — Chapitre C2 — Manim
- **Description visuelle** : Quatre panneaux chronologiques de gauche à droite : condensation de la chromatine, enveloppe nucléaire qui se fragmente, alignement des chromosomes sur la plaque équatoriale, attache des fibres du fuseau aux centromères.
- **Commentaire (fr)** : « Première phase, la prophase : la chromatine se condense en chromosomes visibles, chacun formé de deux chromatides sœurs reliées au centromère. L'enveloppe nucléaire se fragmente et disparaît, tandis que le fuseau mitotique commence à se former entre les deux pôles. Deuxième phase, la métaphase : les chromosomes s'alignent sur la plaque équatoriale, ligne imaginaire au centre de la cellule, et les fibres du fuseau s'attachent solidement à chaque centromère, prêts pour la séparation. Chaque chromosome occupe sa place sur la plaque équatoriale. À la fin de la métaphase, tous les centromères sont attachés et la cellule vérifie cet alignement avant de passer à l'anaphase : un point de contrôle essentiel. » (107 mots)
- **Éléments à l'écran** : « Prophase et métaphase : condensation, puis alignement » — termes : Prophase, Métaphase, Plaque équatoriale.
- **Faits** : F02.
- **Moteur** : Manim (process_scene.py) — séquences chromosomiques précises.

### S07 — Anaphase et télophase (192.5 → 237.0 s) — Chapitre C2 — Manim
- **Description visuelle** : Séparation des chromatides sœurs vers les pôles opposés par raccourcissement des fibres du fuseau ; déscondensation en chromatine, formation de deux noyaux, coupure de la cellule en deux cellules filles génétiquement identiques.
- **Commentaire (fr)** : « Troisième phase, l'anaphase : les chromatides sœurs se séparent du centromère et sont attirées vers les pôles opposés par le raccourcissement des fibres du fuseau. Chaque pôle reçoit ainsi un jeu complet et identique de chromatides. Quatrième phase, la télophase : les chromatides arrivent aux pôles, se déscondensent en chromatine, deux nouveaux noyaux se forment autour de chaque jeu, et la membrane plasmique se resserre pour partager la cellule en deux cellules filles. Résultat : deux cellules filles génétiquement identiques à la mère, diploïdes, portant 2n = 46 chromosomes chez l'être humain. Chaque cellule est prête à se diviser à nouveau et elle attend le signal pour commencer un nouveau cycle. » (108 mots)
- **Éléments à l'écran** : « Anaphase et télophase : séparation, puis deux noyaux » — termes : Anaphase, Télophase, Cellules filles.
- **Faits** : F02, F04.
- **Moteur** : Manim (process_scene.py) — cinétique exacte des chromatides.

### S08 — Fuseau mitotique et plaque équatoriale (237.0 → 274.5 s) — Chapitre C3
- **Description visuelle** : Microtubules rayonnant des deux pôles vers le centre, chromosomes alignés sur la ligne équatoriale, étiquettes connectées par SmartArrow avec ligne de repère vers chaque structure nommée.
- **Commentaire (fr)** : « Le fuseau mitotique est un ensemble de microtubules organisés par les centrosomes aux deux pôles de la cellule. Ses fibres polaires rayonnent vers le centre et guident les chromosomes sur la plaque équatoriale. Observez ce ballet précis : sans le fuseau, aucun alignement ni aucune séparation n'est possible, et la division échoue. Chaque chromosome occupe sa place sur la plaque équatoriale. À l'anaphase, les mêmes fibres raccourcissent pour tracter les chromatides sœurs vers leurs pôles respectifs. Observez les centrosomes : ils organisent tout le fuseau et guident chaque chromatide vers sa destination. » (90 mots)
- **Éléments à l'écran** : « Fuseau mitotique et plaque équatoriale » — termes : Fuseau mitotique, Plaque équatoriale.
- **Faits** : F02.

### S09 — Mitose contre amitose (274.5 → 312.0 s) — Chapitre C3
- **Description visuelle** : Écran divisé : mitose à droite (lu en premier, sens RTL), amitose à gauche, chaque côté avec son code couleur de domaine et une pastille « contre » au centre de l'écran.
- **Commentaire (fr)** : « L'amitose est une division directe et simple : le noyau se scinde sans condensation des chromosomes ni formation de fuseau. La mitose est une division indirecte, ordonnée en quatre phases, qui garantit l'identité génétique parfaite des deux cellules filles, conservant le 2n. L'amitose existe chez certaines amibes, mais elle ne maîtrise pas la ségrégation des chromosomes. La mitose reste la division de référence pour tous les tissus de votre corps. Contrairement à la méiose, la mitose ne crée pas de diversité génétique : elle produit des clones parfaits de la cellule mère. » (90 mots)
- **Éléments à l'écran** : « Mitose contre amitose : indirecte vs directe ».
- **Faits** : —.

### S10 — Le cycle cellulaire et la phase S (312.0 → 352.0 s) — Chapitre C4
- **Description visuelle** : Disque circulaire où l'interphase occupe la majeure partie et la mitose une petite tranche ; mise en évidence de la phase S (réplication de l'ADN) avant la division, avec l'indication « environ 24 heures » présentée comme une estimation.
- **Commentaire (fr)** : « La mitose s'inscrit dans le cycle cellulaire, qui alterne une longue interphase et une brève phase de division. Durant l'interphase, la cellule croît et duplique son matériel génétique pendant la phase S : c'est la réplication de l'ADN, avant toute division. La durée totale du cycle est d'environ 24 heures selon le type cellulaire, mais seule une petite partie est occupée par la mitose elle-même. Aucun doublement de l'ADN n'a lieu durant la mitose. Une idée reçue affirme que la mitose divise le nombre de chromosomes par deux : c'est faux, c'est le rôle de la méiose. » (96 mots)
- **Éléments à l'écran** : « Cycle cellulaire : interphase longue, mitose courte » — termes : Cycle cellulaire, Réplication de l'ADN.
- **Faits** : F06 (phase S), F05 (≈24 h, présenté comme estimation générale, non absolue).

### S11 — Proportions du cycle cellulaire (352.0 → 379.0 s) — Chapitre C4
- **Description visuelle** : Même disque du cycle avec l'interphase en grand arc et la mitose en tranche fine ; texte « Aucun doublement de l'ADN durant la mitose » affiché en bas de l'écran.
- **Commentaire (fr)** : « Le cycle cellulaire alterne une longue interphase, où la cellule croît et réplique son ADN, et une brève phase de division mitotique. Observez le disque : l'interphase occupe la majeure partie du cycle, la mitose une petite tranche seulement. La phase S prépare silencieusement la division : chaque chromosome sera dupliqué avant que la mitose ne commence. » (64 mots)
- **Éléments à l'écran** : « L'interphase occupe la majeure partie du cycle » — termes : Cycle cellulaire, Interphase.
- **Faits** : F05, F06.

### S12 — Quiz : quelle formule après la mitose ? (379.0 → 405.5 s)
- **Description visuelle** : Carte question : une cellule humaine en mitose donne deux cellules filles de formule ... Quatre options, la bonne (2n = 46) se révèle en vert après 12 secondes avec icône check-circle, les mauvaises s'estompent.
- **Commentaire (fr)** : « Question : une cellule humaine en division mitotique donne deux cellules filles de formule chromosomique 2n égale 46 ou n égale 23 ? Réfléchissez un instant. La bonne réponse : 2n égale 46. La mitose conserve le nombre de chromosomes ; seule la méiose le divise par deux pour former les gamètes. Attention à ne pas confondre avec la méiose, qui produit les cellules sexuelles haploïdes. » (62 mots)
- **Éléments à l'écran** : « Quiz : quelle formule chromosomique après la mitose ? ».
- **Faits** : F01.

### S13 — Carte mentale du résumé (405.5 → 442.5 s)
- **Description visuelle** : Carte mentale : nœud central « La mitose » et six branches avec icônes : définition, quatre phases, fuseau et plaque équatoriale, cycle cellulaire, 2n = 46, rôles biologiques ; traits de liaison dessinés successivement.
- **Commentaire (fr)** : « Retenons l'essentiel. La mitose est une division cellulaire indirecte produisant deux cellules filles génétiquement identiques à la mère, avec conservation de 2n = 46. Ses quatre phases — prophase, métaphase, anaphase, télophase — enchaînent condensation, alignement sur la plaque équatoriale, séparation des chromatides et formation de deux noyaux. Elle assure croissance, réparation des tissus et reproduction asexuée. Cette maîtrise des étapes est essentielle pour réussir les exercices d'application du chapitre. Observez les schémas : le comportement des chromosomes révèle le stade mitotique. » (89 mots)
- **Éléments à l'écran** : « Retenons : 2n = 46, 4 phases, 2 cellules filles » — termes : Mitose, Cellules filles.
- **Faits** : F01, F02, F04.

### S14 — Fin et appel à l'action (442.5 → 453.0 s)
- **Description visuelle** : Logo de la chaîne avec pouls de lumière, carte d'abonnement dégradée, et carte annonçant le lesson suivant.
- **Commentaire (fr)** : « Ce cours est terminé. Abonnez-vous à EDUAI Learning pour ne manquer aucun chapitre de SVT. À la semaine prochaine pour un nouveau chapitre ! » (23 mots)
- **Éléments à l'écran** : « Abonnez-vous à EDUAI Learning ».
- **Faits** : —.

## Conformité structurelle

| Règle | Valeur | Statut |
|-------|--------|--------|
| Scènes minimum | 14 (≥ 5) | OK |
| Scène intro (S01) | 11.5 s (8–12) | OK |
| Scène objectifs (S02) | 14.0 s (10–15) | OK |
| Scène quiz unique (S12) | 26.5 s (20–28) | OK |
| Scène résumé (S13) | 37.0 s (28–40) | OK |
| Scène outro (S14) | 10.5 s (8–12) | OK |
| Durée de chaque scène | [4, 45] s | OK |
| Durée totale | 453.0 s (360–480) | OK |
| Mots commentaire total | 1 080 (900–1 154) | OK |
| Scènes Blender | 1 (max 1) | OK |
| Langue cohérente | français partout | OK |
| Continuité `start` | enchaînement sans faille | OK |
