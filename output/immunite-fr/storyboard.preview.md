# Prévisualisation du storyboard — L'immunité : maintien de l'intégrité de l'organisme

**Durée totale** : 7:04 (424.5 secondes) — **992 mots** de commentaire vocal
**Langue** : fr — sens de lecture LTR, flèches de séquence vers la droite
**Distribution des moteurs** : Remotion ×12 | Manim ×5 | Blender ×1

## Frise chronologique

| Scène | Titre | Type | Moteur | Durée | De → À | Mots | Chapitre |
|---|---|---|---|---|---|---|---|
| S01 | Accroche : l'usine à anticorps | intro | Remotion | 11.5 s | 0:00 → 0:12 | 25 | — |
| S02 | Objectifs du cours | objectives | Remotion | 16.0 s | 0:12 → 0:28 | 36 | — |
| S03 | Le soi et le non soi | concept | Remotion | 24.5 s | 0:28 → 0:52 | 58 | Le soi et le non soi |
| S04 | ABO, Rhésus et transfusions | comparison | Remotion | 34.5 s | 0:52 → 1:26 | 83 | Le soi et le non soi |
| S05 | Greffe, HLA et histocompatibilité | concept | Remotion | 27.5 s | 1:26 → 1:54 | 65 | Le soi et le non soi |
| S06 | Quatre propriétés, deux réponses | concept | Remotion | 26.5 s | 1:54 → 2:20 | 62 | Les acteurs de l'immunité spécifique |
| S07 | Moelle osseuse et thymus | process | Remotion | 28.5 s | 2:20 → 2:49 | 67 | Les acteurs de l'immunité spécifique |
| S08 | L'anticorps en forme de Y | concept | Remotion | 23.5 s | 2:49 → 3:12 | 55 | Les acteurs de l'immunité spécifique |
| S09 | Induction : présentation et coopération | process | Manim | 26.5 s | 3:12 → 3:39 | 62 | Déroulement de la réponse immunitaire spécifique |
| S10 | Sélection et multiplication clonale | process | Manim | 26.5 s | 3:39 → 4:06 | 63 | Déroulement de la réponse immunitaire spécifique |
| S11 | Effectrice humorale : neutraliser puis digérer | process | Manim | 24.5 s | 4:06 → 4:30 | 57 | Déroulement de la réponse immunitaire spécifique |
| S12 | Lyse de la cellule cible (3D) | process | Blender | 22.0 s | 4:30 → 4:52 | 51 | Déroulement de la réponse immunitaire spécifique |
| S13 | La mémoire immunologique | diagram | Remotion | 19.0 s | 4:52 → 5:11 | 44 | Déroulement de la réponse immunitaire spécifique |
| S14 | Allergie : la fausse alerte | process | Manim | 24.0 s | 5:11 → 5:35 | 56 | Dysfonctionnement du système immunitaire |
| S15 | VIH : le pirate des LT4 | process | Manim | 26.5 s | 5:35 → 6:02 | 62 | Dysfonctionnement du système immunitaire |
| S16 | Quiz : la règle des transfusions | quiz | Remotion | 22.0 s | 6:02 → 6:24 | 51 | — |
| S17 | La carte de l'immunité | summary | Remotion | 29.0 s | 6:24 → 6:52 | 69 | — |
| S18 | Prochaines étapes | outro | Remotion | 12.0 s | 6:52 → 7:04 | 26 | — |

Scène en **Blender** : S12 uniquement (22.0 s, lyse de la cellule cible (3d), construction depuis la bibliothèque 3D).

## Cartes des scènes

### S01 — Accroche : l'usine à anticorps · Remotion · 11.5 s

- **Ce qui est vu** : Fond kaki du laboratoire, titre du cours qui descend avec un rebond léger, puis compteur géant qui grimpe jusqu'à 5000 avec un éclat vert et une icône virus pulsante ; badge final « 5000 anticorps chaque seconde ».
- **Mouvement** : AnimatedTitle en rebond spring ; CounterStat de 0 à 5000 sur 40 frames avec glow secondary ; Icon virus pulsant avec éclat ; fade out propre en fin de scène.
- **À l'écran** : « 5000 anticorps produits chaque seconde » — termes : Anticorps, Plasmocyte
- **Commentaire** : « Chaque seconde, vos plasmocytes peuvent produire cinq mille anticorps. Une armée moléculaire sur mesure. Comment votre corps sait-il exactement qui détruire et qui épargner ? » (25 mots)
- **Pourquoi ce moteur** : Le choc numérique 5000 anticorps par seconde, fait documenté du manuel, ouvre la curiosité dans les dix premières secondes.

### S02 — Objectifs du cours · Remotion · 16.0 s

- **Ce qui est vu** : Quatre cartes verre empilées verticalement, chacune avec une icône (éprouvettes, courbe, couches, alerte) et un objectif majeur du thème ; ligne d'accent verte sous le titre.
- **Mouvement** : CalloutBadge x4 en stagger de 6 frames avec teintes info puis warning ; icônes 48px par carte ; AnimatedTitle avec sous-titre « Ce que vous saurez à la fin ».
- **À l'écran** : « Marqueurs du soi · RIMH/RIMC · Déroulement · Allergies & SIDA » — termes : Marqueurs du soi, RIMH, RIMC, HLA
- **Commentaire** : « Au programme : identifier les marqueurs du soi, de l'ABO aux molécules HLA ; distinguer immunité humorale et immunité cellulaire ; dérouler la réponse immunitaire spécifique, étape par étape ; et enfin comprendre allergies et SIDA. » (36 mots)
- **Pourquoi ce moteur** : La carte du voyage annonce les quatre blocs du thème en une seule scène d'anticipation, sans surcharger l'écran.

### S03 — Le soi et le non soi · Remotion · 24.5 s

- **Ce qui est vu** : Deux greffons de peau côte à côte : celui du même patient se vascularise (vert), celui d'autrui se dessèche et se rejette (rouge) ; puis une cellule dont le badge épitope déclenche une alerte immunitaire.
- **Mouvement** : DiagramLabel des deux greffons à 12 et 18 frames ; SmartArrow direction left avec libellés tolérance/rejet ; CalloutBadge success pour le soi, warning pour l'antigène.
- **À l'écran** : « Tolérer le soi, rejeter le non soi » — termes : Soi, Non soi, Antigène, Épitope
- **Commentaire** : « Commençons par un paradoxe médical : la peau greffée est acceptée sur une brûlure du même patient, mais rejetée sur un autre. L'organisme tolère le soi et refuse le non soi. Un antigène est toute molécule étrangère capable de déclencher une réponse immunitaire : microbe, toxine, pollen ou cellule d'allogreffe. Sa signature précise, l'épitope, oriente toute la défense. » (58 mots)
- **Pourquoi ce moteur** : Le paradoxe de la greffe de peau (manuel p.266) matérialise la notion abstraite de soi/non soi dès l'ouverture du chapitre 1.

### S04 — ABO, Rhésus et transfusions · Remotion · 34.5 s

- **Ce qui est vu** : Tableau ABO à quatre colonnes animées (agglutinogènes en haut, agglutinines en bas) ; règle d'or en FormulaCard ; compteur 85 % pour le Rhésus ; schéma mère/nouveau-né avec badge anti-D 72 h.
- **Mouvement** : Colonnes du tableau en stagger ; FormulaCard « agglutinogène × agglutinine : jamais ensemble » ; CounterStat jusqu'à 85 avec suffixe % ; CalloutBadge info anti-D 72 heures.
- **À l'écran** : « Jamais agglutinogène et agglutinine ensemble » — termes : Agglutinogène, Agglutinine, Rhésus, Maladie hémolytique
- **Commentaire** : « Sur les hématies se trouvent des glycoprotéines, les agglutinogènes A et B ; dans le plasma circulent des anticorps, les agglutinines anti-A et anti-B. Une règle d'or : un agglutinogène et son agglutinine ne coexistent jamais dans le même sang, sinon l'agglutination bloque la circulation. C'est la règle des transfusions. Autre marqueur : le facteur Rhésus, présent chez 85 % des sujets ; il explique la maladie hémolytique du nouveau-né, évitée par une injection d'anticorps anti-D dans les 72 heures qui suivent l'accouchement. » (83 mots)
- **Pourquoi ce moteur** : Le tableau ABO et le compteur 85 % transforment la règle de transfusion en réflexe visuel vérifiable au bac.

### S05 — Greffe, HLA et histocompatibilité · Remotion · 27.5 s

- **Ce qui est vu** : BarChart horizontal : survie du greffon 100 % entre jumeaux, 50 % entre apparentés, 0 % entre inconnus ; puis une cellule avec antennes HLA I et II en DiagramLabel ; frise du rejet : 12 jours puis 4 jours.
- **Mouvement** : BarChart 3 barres spring séquentielles ; DiagramLabel HLA I / HLA II à 20 et 32 frames ; frise du rejet avec SmartArrow et badges réponse primaire/réponse secondaire.
- **À l'écran** : « HLA : la carte d'identité de chaque cellule » — termes : HLA, CMH, Histocompatibilité, Allogreffe
- **Commentaire** : « Pour les greffes, la statistique est nette : greffons acceptés entre vrais jumeaux, rejetés entre personnes non apparentées. La réussite augmente avec le degré de parenté. En cause : les marqueurs HLA, découverts par Jean Dausset en 1956. Ces glycoprotéines recouvrent toute cellule nucléée ; identiques, c'est l'histocompatibilité ; différentes, le greffon est rejeté en douze jours, puis en quatre jours lors d'une seconde greffe. » (65 mots)
- **Pourquoi ce moteur** : Le BarChart reprend le tableau documenté du manuel p.267 ; les HLA sont la seule vraie étiquette de compatibilité tissulaire.

### S06 — Quatre propriétés, deux réponses · Remotion · 26.5 s

- **Ce qui est vu** : Quatre badges propriétés (spécificité, mémoire, diversité, transférabilité) ; puis écran partagé : sérum qui protège contre la diphtérie (RIMH) contre lymphocytes qui protègent contre la tuberculose (RIMC).
- **Mouvement** : ComparisonSplit a=RIMH, b=RIMC après l'intro des badges ; CalloutBadge tone info pour chaque propriété ; Icon syringe et bacteria en tête de chaque côté.
- **À l'écran** : « RIMH : anticorps · RIMC : lymphocytes » — termes : Spécificité, Mémoire, Transférabilité, RIMH, RIMC
- **Commentaire** : « Passons aux acteurs. L'immunité spécifique possède quatre propriétés : spécificité, mémoire immunologique, diversité et transférabilité. Les expériences de transfert le montrent : le sérum d'un animal immunisé protège contre la diphtérie, mais pas contre la tuberculose ; les lymphocytes vivants font l'inverse. Deux réponses coexistent donc : la RIMH, à médiation humorale par anticorps, et la RIMC, à médiation cellulaire par lymphocytes. » (62 mots)
- **Pourquoi ce moteur** : L'écran partagé fixe définitivement la distinction RIMH/RIMC issue des expériences de transfert du document 4.

### S07 — Moelle osseuse et thymus · Remotion · 28.5 s

- **Ce qui est vu** : Schéma de flux : cellule souche dans la moelle osseuse, deux branches (LB avec récepteurs en Y, LT migrant vers le thymus avec TCR) puis stockage dans les organes lymphoïdes secondaires ; encart souris nude avec badge 3 mois.
- **Mouvement** : SmartArrow branchées dans deux directions ; DiagramLabel moelle/thymus ; CounterStat 3 mois pour la souris nude ; CalloutBadge warning « sans thymus, pas de RIMC ».
- **À l'écran** : « LB mûrissent dans la moelle, LT dans le thymus » — termes : Moelle osseuse, Thymus, TCR, Immunocompétence, Souris nude
- **Commentaire** : « Tous les lymphocytes naissent dans la moelle osseuse rouge, à partir de cellules souches. Une partie y achève sa maturation : les LB, armés d'immunoglobulines de surface en forme de Y. Les autres migrent vers le thymus et acquièrent le récepteur TCR : ce sont les LT. La preuve expérimentale ? La souris nude, sans thymus, vit trois mois à peine et accepte des greffes d'espèces voisines. » (67 mots)
- **Pourquoi ce moteur** : Le flux de maturation est un schéma fonctionnel type bac ; l'encart souris nude documente expérimentalement le rôle du thymus.

### S08 — L'anticorps en forme de Y · Remotion · 23.5 s

- **Ce qui est vu** : Grand schéma d'anticorps en Y : chaînes lourdes et légères colorées, ponts disulfures, extrémités variables qui s'illuminent sur un épitope, fragment Fc qui vient se poser sur un macrophage.
- **Mouvement** : DiagramLabel x5 (chaîne H, chaîne L, ponts disulfures, site variable, fragment Fc) en décalage de 12 frames ; SmartArrow du Fc vers le phagocyte avec libellé opsonisation ; glow success sur la fixation.
- **À l'écran** : « Extrémités variables : reconnaître. Fragment Fc : agir. » — termes : Immunoglobuline, Chaîne lourde H, Chaîne légère L, Pont disulfure, Opsonisation
- **Commentaire** : « Zoom sur l'effecteur de la RIMH : l'anticorps, une immunoglobuline. Sa forme en Y assemble quatre chaînes, deux lourdes et deux légères, reliées par des ponts disulfures. Les extrémités variables forment le site de reconnaissance d'un épitope précis ; le fragment constant Fc, la queue, assure la fonction effectrice : se poser sur un phagocyte. » (55 mots)
- **Pourquoi ce moteur** : La structure-fonction de l'anticorps est un classique du bac ; le schéma porte les cinq légendes attendues dans l'exercice du manuel p.301.

### S09 — Induction : présentation et coopération · Manim · 26.5 s

- **Ce qui est vu** : Dans un organe lymphoïde secondaire : le macrophage ingère l'antigène, expose le complexe HLA II-peptide ; le TCR d'un LT4 complémentaire s'y lie ; éclat IL1 puis IL2 qui se propage vers LB, LT4 et LT8.
- **Mouvement** : Séquence de mobjects : ingestion, présentation, double reconnaissance, IL1, IL2 ; flèches de coopération dessinées séquentiellement ; glow sur les deux interleukines.
- **À l'écran** : « Macrophage présente, LT4 activent, IL2 amplifie » — termes : CPAg, HLA II, IL1, IL2, Coopération cellulaire
- **Commentaire** : « L'infection franchit les barrières naturelles : la réponse spécifique s'installe dans les organes lymphoïdes secondaires, rate et ganglions. Le macrophage ingère l'antigène et présente ses peptides associés au HLA de classe II : c'est la cellule présentatrice. Les LT4 complémentaires sont sélectionnés, puis activés par l'interleukine 1. Ils libèrent l'interleukine 2, qui amplifie tous les lymphocytes spécifiques : LB, LT4 et LT8. » (62 mots)
- **Pourquoi ce moteur** : Mécanisme séquentiel précis (présentation, double signal, interleukines) : Manim est le moteur adapté à la précision scientifique.

### S10 — Sélection et multiplication clonale · Manim · 26.5 s

- **Ce qui est vu** : Nuage de dizaines de clones (cercles variés) ; un antigène étoile passe et n'éclaire que le clone complémentaire ; le clone retenu se multiplie en pile de cellules puis se scinde en effecteurs et en cellules mémoire.
- **Mouvement** : Animation de tri : les clones non sélectionnés s'estompent ; mitoses successives avec compteur de cellules ; séparation visuelle mémoire (bleu) contre effecteurs (vert).
- **À l'écran** : « L'antigène sélectionne son clone » — termes : Sélection clonale, Multiplication clonale, Cellules mémoire
- **Commentaire** : « L'antigène joue alors au tri sévère : parmi des millions de clones préexistants, seuls ceux dont les récepteurs correspondent à ses épitopes sont retenus. C'est la sélection clonale. Le clone sélectionné se multiplie par mitoses successives, puis se différencie : plasmocytes du côté de la RIMH, LT cytotoxiques du côté de la RIMC ; une partie devient cellules mémoire, à très longue vie. » (63 mots)
- **Pourquoi ce moteur** : Le tri parmi des millions de clones est intrinsèquement séquentiel et quantitatif : Manim l'exprime mieux qu'une carte statique.

### S11 — Effectrice humorale : neutraliser puis digérer · Manim · 24.5 s

- **Ce qui est vu** : Plasmocyte usine qui éjecte une cascade d'anticorps (compteur jusqu'à 5000 par seconde) ; anticorps chevauchant une bactérie en complexe immun ; molécules de complément qui perforent la membrane ; macrophage qui avale le tout.
- **Mouvement** : NumberMobject de 0 à 5000 ; complexe immun qui se verrouille ; pores qui apparaissent sur la membrane bactérienne ; opsonisation par le fragment Fc puis absorption par le macrophage.
- **À l'écran** : « Complexe immun, complément, opsonisation » — termes : Complexe immun, Complément, Opsonisation, Plasmocyte
- **Commentaire** : « Première riposte, la phase effectrice humorale. Un plasmocyte produit jusqu'à cinq mille anticorps par seconde. Fixés sur l'antigène, ils forment le complexe immun qui neutralise le microbe. Le complément, activé par ces complexes, perce la membrane bactérienne de pores mortels. Enfin, l'opsonisation : les anticorps posent le microbe sur les récepteurs des macrophages, et la phagocytose s'accélère. » (57 mots)
- **Pourquoi ce moteur** : Chaîne de trois mécanismes successifs avec une donnée chiffrée documentée : la précision de Manim s'impose.

### S12 — Lyse de la cellule cible (3D) · Blender · 22.0 s

- **Ce qui est vu** : Volume 3D : cellule infectée en coupe (noyau et organites du builder cellule somatique) ; un LT cytotoxique sphérique s'approche ; des canaux de perforine s'ouvrent sur la membrane, des particules s'échappent et la cellule se vide.
- **Mouvement** : build_somatic_cell(scale=1.2) comme cellule cible ; LT en sphère glassée issue du THEME ; animation des canaux par déplacement de cylindres ; random.seed fixe ; labels hors 3D, en couche Remotion.
- **À l'écran** : « Perforine : des canaux mortels » — termes : LTc, Perforine, Lyse, Cellule cible
- **Commentaire** : « Face à une cellule infectée, la RIMC déploie ses unités d'élite. Le LT cytotoxique reconnaît le peptide viral associé au HLA de classe I, puis s'y colle. Il libère la perforine qui polymérise et perce la membrane de canaux. L'eau et les enzymes protéolytiques s'engouffrent : la cellule cible se lyse. » (51 mots)
- **Pourquoi ce moteur** : Le seul moment du thème qui gagne un vrai volume : la lyse en 3D est percutante et le builder de la bibliothèque existe déjà.

### S13 — La mémoire immunologique · Remotion · 19.0 s

- **Ce qui est vu** : LineChart double : courbe primaire (pic faible et tardif) contre courbe secondaire (pic haut et précoce) ; badge cellules mémoire à longue vie ; CalloutBadge success sur le rappel vaccinal.
- **Mouvement** : LineChart points primaires puis secondaires avec seuil protection ; flash success au second pic ; CalloutBadge « rappel = protection renforcée ».
- **À l'écran** : « Réponse secondaire : plus rapide, plus forte » — termes : Mémoire immunologique, Réponse primaire, Réponse secondaire, Rappel vaccinal
- **Commentaire** : « Retenez cette courbe : après une seconde injection du même antigène, la production d'anticorps devient plus rapide, plus intense, plus durable qu'à la première rencontre. Les cellules mémoire, stockées depuis le premier contact, en sont responsables. C'est la mémoire immunologique, fondement du rappel vaccinal. » (44 mots)
- **Pourquoi ce moteur** : Les deux courbes sont données quantitativement par le manuel (document 26, p.297) : LineChart est fait pour cela.

### S14 — Allergie : la fausse alerte · Manim · 24.0 s

- **Ce qui est vu** : Premier contact : LB puis plasmocyte, IgE qui se posent sur les mastocytes (sensibilisation) ; second contact : allergène qui croise deux IgE, dégranulation, gouttes d'histamine et symptômes (rougeur, asthme).
- **Mouvement** : Deux temps séparés par un fondu ; dégranulation en particules ; pictogrammes symptômes ; badge 10 % de la population touchée.
- **À l'écran** : « IgE + mastocytes + histamine = allergie » — termes : Allergène, IgE, Mastocyte, Histamine, Choc anaphylactique
- **Commentaire** : « Et quand la défense tourne à l'excès ? Un allergène, pollen, médicament ou poussière, pourtant inoffensif, déclenche des IgE qui viennent sensibiliser les mastocytes de la peau et des muqueuses. Au second contact, la liaison allergène-IgE libère brutalement l'histamine : vasodilatation, sécrétion de mucus, contraction des muscles lisses. Rougeurs, asthme, voire choc anaphylactique : c'est l'allergie. » (56 mots)
- **Pourquoi ce moteur** : Mécanisme en deux contacts étroitement séquentiel : Manim, avec les étapes exactes du document 1 du chapitre 4.

### S15 — VIH : le pirate des LT4 · Manim · 26.5 s

- **Ce qui est vu** : Virus avec deux brins ARN et une transcriptase reverse ; fixation sur le CD4 d'un LT4 ; ARN transcrit en ADN ; provirus intégré au chromosome ; bourgeonnement de nouveaux virus, LT4 qui pâlit ; courbe LT4 qui s'effondre.
- **Mouvement** : Étapes 1 à 9 du document 5 (p.333) numérotées séquentiellement ; ADN viral en spirale qui s'insère dans le chromosome ; courbe LT4 décroissante en fond ; badge maladies opportunistes.
- **À l'écran** : « Le VIH détourne et détruit les LT4 » — termes : VIH, CD4, Transcriptase reverse, Provirus, Maladies opportunistes
- **Commentaire** : « Dernier cas, le plus grave : le SIDA, causé par le VIH, identifié en 1983. Ce rétrovirus porte deux ARN et une transcriptase reverse. Il se fixe sur les récepteurs CD4 des LT4 et des macrophages. L'ARN viral est transcrit en ADN, puis le provirus s'intègre au chromosome du LT4. Les LT4 détruits, l'orchestration entière s'effondre : maladies opportunistes, phase SIDA déclarée. » (62 mots)
- **Pourquoi ce moteur** : Les neuf étapes du mode d'action du VIH sont une séquence précise : Manim, fidèle au document 5 du manuel.

### S16 — Quiz : la règle des transfusions · Remotion · 22.0 s

- **Ce qui est vu** : QuizCard avec la question et quatre options ; compte à rebours discret ; révélation de la bonne réponse avec explication animée et FormulaCard rappelant la règle ABO.
- **Mouvement** : QuizCard options en stagger ; revealAt=540 (18 s) ; après révélation, CalloutBadge success avec la règle d'or ; question : pourquoi les hématies du donneur s'agglutinent-elles chez le receveur ? Option correcte : les agglutinines du receveur fixent les agglutinogènes du donneur. Distracteurs : les agglutinines du donneur fixent les agglutinogènes du receveur ; les HLA du donneur diffèrent ; les hématies se reconnaissent entre elles.
- **À l'écran** : « Pourquoi les hématies du donneur s'agglutinent-elles ? » — termes : Agglutination, Agglutinines du receveur
- **Commentaire** : « Petit test. Lors d'une transfusion, pourquoi les hématies du donneur peuvent-elles s'agglutiner chez le receveur ? Prenez le temps de réfléchir. Oui : les agglutinines du receveur rencontrent les agglutinogènes du donneur, jamais l'inverse. Les anticorps du donneur, dilués dans le plasma, ne comptent pas. Voilà le piège classique du bac. » (51 mots)
- **Pourquoi ce moteur** : Question type bac sur la règle de transfusion, avec explication complète après révélation pour ancrer le mécanisme.

### S17 — La carte de l'immunité · Remotion · 29.0 s

- **Ce qui est vu** : SummaryMap centré sur « L'immunité » avec six branches : soi/non-soi (HLA), transfusions ABO-Rh, acteurs (LB, LT, macrophage), RIMH, RIMC, mémoire et vaccin ; badges marginaux allergies (excès) et SIDA (déficit).
- **Mouvement** : SummaryMap branches en stagger de 6 frames ; pulsation du centre ; deux CalloutBadge marginaux « allergie = excès » et « SIDA = déficit » ; showProgress conservé.
- **À l'écran** : « Soi/non-soi · Acteurs · RIMH · RIMC · Mémoire » — termes : HLA, Anticorps, LTc, Mémoire immunologique
- **Commentaire** : « Résumons. Le soi se distingue du non soi grâce aux marqueurs ABO, Rhésus et HLA. L'immunité spécifique déploie une RIMH par anticorps et une RIMC par LT cytotoxiques, sous l'effet de la coopération cellulaire et des interleukines. Trois idées à graver : la reconnaissance du non soi dans le contexte du soi, la coopération indispensable entre acteurs, et la mémoire qui protège longtemps. Ces schémas-là reviennent souvent au bac. » (69 mots)
- **Pourquoi ce moteur** : La synthèse reprend les quatre chapitres en une carte mémorisable, conforme au schéma final de synthèse du manuel p.321.

### S18 — Prochaines étapes · Remotion · 12.0 s

- **Ce qui est vu** : EndCard avec titre du cours, logo EDUAI, bouton s'abonner animé et aperçu de la prochaine vidéo (chapitre 1 détaillé) sur fond kaki apaisé.
- **Mouvement** : EndCard standard ; pulse du bouton ; showProgress désactivé ; fade final vers le noir.
- **À l'écran** : « Révise les schémas, abonne-toi, réussis le bac » — termes : —
- **Commentaire** : « Il ne vous reste plus qu'à réviser les schémas de synthèse. Abonnez-vous pour la suite : nous détaillerons chaque chapitre. Bon courage pour le bac ! » (26 mots)
- **Pourquoi ce moteur** : Clôture courte aux 8 à 12 secondes réglementaires avec appel à l'action du canal.

## Décisions en attente de votre approbation

1. Accroche : « Chaque seconde, vos plasmocytes peuvent produire cinq mille anticorps. Une armée moléculaire sur mesure. Comment votre corps sait-il exactement qui détruire et qui épargner ? »
2. Scène Blender unique : S12 à 4:30 (22.0 s) — lyse d'une cellule cible par les LTc en volume.
3. Question du Quiz (S16) : « Pourquoi les hématies du donneur s'agglutinent-elles ? » — la réponse révélée porte sur la règle des agglutinines du receveur.

**Écrivez** : « J'approuve » pour lancer la construction, ou le numéro de scène et ce que vous voulez changer.
