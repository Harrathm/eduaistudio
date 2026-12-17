# Rapport de revue scientifique et visuelle — `les-fondations-du-machine-learning`

- **Date** : 2026-12-12
- **Périmètre** : `lesson.json` (faits F01–F12) + `storyboard.json` v2 (463,0 s, 13 scènes) + `voice/voice.json` + codes Remotion/Manim + previews/stills `render/scenes/`
- **validate.py** : `storyboard.json` **PASS** (0 échec, 0 warning) ; `voice/voice.json` **PASS**
- **Méthode** : extraction de frames à timestamps multiples (S06/S07/S10 Manim, ffprobe 41,27 s / 43,47 s / 40,87 s) + stills frais générés en zone temporaire aux frames critiques (S05 f650, S09 f700/f1150, S12 f900) + contrôle des timings mot-à-mot de `voice.json`. Aucun fichier du cours modifié.

## Décision

> **مقبول** (accepté — décision finale après re-revue du 2026-12-12, section « Re-revue » en fin de document ; elle lève le « مرفوض — يحتاج تعديلات » initial après vérification des corrections B1–B5)

Le fond scientifique (faits, frontière droite, absence d'équation inventée, boucle RL à 5 éléments) est **conforme**. Toutes les corrections bloquantes (synchronisation S05/S07/S09, chevauchement S09, unités S05) ont été vérifiées sur frames fraîches aux timestamps critiques contre `voice.json` et sont levées — voir section « Re-revue » pour les preuves correction par correction.

## Verdict par scène

| Scène | Verdict | Preuve principale |
|---|---|---|
| S01 (intro) | **OK** | Titre + badge « MODULE 1 » conformes ; générique animé < 90 frames |
| S02 (hook) | Mineur | Samuel 1959 (F08) présent mais affiché « **1,959** » (séparateur de milliers sur une année, still f450) ; icônes brain/zap/play ≠ icônes prévues (chat/voiture/damier), sens équivalent |
| S03 (objectifs) | **OK** | 5 objectifs révélés en phase avec la voix ; chips agent/environnement/état/action/récompense (f1050) |
| S04 (3 paradigmes) | **OK** | F01 respecté ; fenêtres d'activation calées (supervisé 3,3 s, non-supervisé 12,2 s, renforcement 21,1 s dans `voice.json`) |
| S05 (features/labels) | **BLOQUANT** | Carte « Prédiction : Chien » à 800 f = 26,7 s alors que la voix dit « prédit : chien » à 20,6–21,5 s — still f650 (21,7 s) : « ? » toujours affiché, aucune carte. En-têtes « Taille (cm) / Poids (kg) » : unités absentes des faits (F07 = « unités ») et physiquement absurdes (chat 135 kg) |
| S06 (classification, Manim) | **OK** | Frontière = **droite unique** à tous les timestamps (t15→t36), aucune courbe ; (105, 140) → « Prédiction : Chien » (F02/F03/F06/F07) ; carte prédiction ~1 s après le mot « chien » (21,7 s) : lot tolérable |
| S07 (régression, Manim) | **BLOQUANT (sync)** | Contenu conforme (6 points, 100 m²→252 000 € F09, ≈288 000 € à 105 m² F10, **aucune équation affichée** aux frames t8→t36), mais l'annotation « pente = … » s'efface à 24,2 s alors que la voix dit « pente » à 26,85 s ; la projection/l'étiquette 288 000 € apparaît à ~28 s, soit ~7 s **avant** la phrase (105 à 32,9 s, 288 à 35,4 s) |
| S08 (clustering) | Mineur | Clusters formés pendant la phrase (13,3 s) ✓ ; mais ellipses non légendées « Cluster 1/2 » comme prévu au storyboard, ellipses à ~20 s (~3 s après « clusters »), points « chien » en carrés jointifs |
| S09 (visualisation) | **BLOQUANT** | Ellipses du panneau droit à 450+560 = 1010 f = 33,7 s alors que « clusters » est dit à 17,2 s — still f700 (23,3 s) : panneau droit sans ellipses. En fin de scène (still f1150), le LowerThird (1030 f) **masque le début de « Même données, questions différentes »** pendant ~7 s |
| S10 (RL, Manim) | **OK** | Boucle Agent→Action→Environnement→État + badge « Récompense +1/−1 » ; badge à 23,9 s, « plus » accentué à 25,2 s pour « plus un » à 25,5 s ✓ ; aucun « Épisode/Return/γ » à l'écran (recherche code+frames : seules mentions en commentaires « Aucun épisode ») |
| S11 (quiz) | Mineur **non bloquant** | Révélation à 425 f = 14,2 s pour « C'est la régression » à 13,4 s ✓. La bonne réponse est en **orange** (`COLORS.state.success` = #FF6B2B, charte 2026) alors que le storyboard décrivait un « liseré vert » : **écart mineur, non bloquant** — l'orange-thème est plus cohérent que le vert demandé. À corriger seulement dans le texte du storyboard |
| S12 (synthèse) | **OK** | « Environnement » contenu dans sa boîte à l'état final (still frais f900) ✓ ; bandeau final à 26,7 s pour « régularités » à 27,6 s ✓ (les 3 colonnes sont visibles tôt, anticipation classique d'une carte de synthèse) |
| S13 (outro) | **OK** | Chips à 310 f pour « régression » à 10,0 s ✓ ; question finale à 18,7 s, en phase avec la voix |

## Corrections bloquantes (avant re-revue)

| # | Scène / élément | Correction attendue (précise) |
|---|---|---|
| B1 | S05 — carte prédiction (`predT`, flèche) | Avancer `predT` 800 f → **~620 f** (20,7 s, juste avant « prédit : chien » 20,6–21,5 s) et la flèche 780 f → ~600 f. Vérification : still à f650 doit montrer « Prédiction : Chien » |
| B2 | S05 — FormulaCard + boîte « En régression » | Avancer 880 f → ~700 f et 1010 f → ~795 f (phrase « En régression… » à 26,4 s = 792 f) ; aujourd'hui elles arrivent 5–7 s après leurs phrases |
| B3 | S09 — ellipses panneau droit + texte bas | Ellipses : passer le délai total de 1010 f à **~520–570 f** (17,3–19 s, aligné sur « clusters » 17,2 s). Chevauchement : faire disparaître « Même données, questions différentes » avant le LowerThird (1030 f) — sur le modèle S11 (fade-out des chips à 900 f) — ou déplacer le texte. Vérification : stills f700 (ellipses présentes) et f1150 (aucun masquage) |
| B4 | S07 — annotation « pente » et projection | Ne pas effacer `slope_group` à 24,2 s : l'afficher à ~25,5 s et le conserver jusqu'à ~30 s (voix « pente » 26,85 s). Retarder `v_proj/h_proj/prix_txt` pour arriver à ~33–35 s (voix 105→288 k€ à 32,9/35,4 s) en rognant les attentes de fin (total 43,5 s inchangé). Vérification : frames t27 (pente visible) et t35 (288 000 € révélé sur sa phrase) |
| B5 | S05 — unités « (cm) / (kg) » | Supprimer les unités inventées → « Taille » / « Poids » seuls (ou « (unités) » comme F07), cohérent avec S06/S09 qui n'affichent aucune unité |

## Anomalies mineures (non bloquantes, à traiter dans le même passage si possible)

| Scène | Anomalie | Traitement suggéré |
|---|---|---|
| S02 | Année formatée « 1,959 » par `CounterStat` | Forcer l'affichage sans séparateur pour les années |
| S08 | Pas d'étiquettes « Cluster 1 / Cluster 2 » sur les ellipses (storyboard) | Ajouter les libellés ou mettre à jour le storyboard |
| S11 | Explication quiz = 17 mots (> 12/élément) ; anneau 15→0 en 12,2 s réelles ; orange ≠ « liseré vert » du storyboard | Raccourcir l'explication, aligner le timer sur 15 s réelles, aligner le texte du storyboard sur l'orange-thème |
| S10 | +1 vert / −1 rouge hors palette navy/orange stricte | Prévu au storyboard et sémantiquement explicite : acceptable ; noter l'exception dans la charte du projet |
| S12 | Audio 38,54 s > scène 37,0 s (dernier mot « profonds » finit à 37,79 s) ; S09 : audio 39,89 s < scène 41,5 s | Écart ≤ 1,6 s toléré par la mission : vérifier au concat qu'aucun mot n'est tronqué (Δ ≤ 2 s) |
| S05/S06 | Valeurs du jeu d'entraînement (92/133, 105/170…) cohérentes entre scènes et issues de la source p.13, mais non énumérées dans `lesson.json` (F11 ne donne que le nombre 5) | Ajouter les couples à l'énoncé F11 lors du passage correctif (traçabilité) |
| Voix (global) | Plusieurs phrases > 15 mots (max 27 en S03) vs ligne directrice générique | Voix Denise **approuvée par l'utilisateur**, débit clair à 150 wpm, `validate.py` PASS : ne pas ré-enregistrer ; viser des phrases plus courtes dans les futurs scripts |

## Contrôles conformes (ne pas rouvrir)

- **Science** : F01 (3 types), F02/F03 (Chat/Chien, Taille/Poids), F06/F07 (105/140→Chien), F08 (Samuel 1959), F09/F10/F12 (252 k€, ≈288 k€, 6 points) vérifiés à l'écran ; frontière droite seule en S06 (la courbe n'est que mentionnée à la voix, ce qui traite la misconception « toujours une droite ») ; **aucune équation chiffrée affichée en S07** (pente/ordonnée internes au code, jamais rendues) ; boucle RL à 5 éléments sans « Épisode/Return/γ » ; ±1 traite la misconception « récompense toujours positive ». Aucun glow dans le code ni les frames ; palette navy/orange respectée (hors ±1 de S10, mineur ci-dessus) ; direction LTR fr partout ; `onScreenText` storyboard ≤ 12 mots/élément (13/13).
- **Timing** : formule manuelle vérifiée — S06 : 99 mots → 41,0 s ✓ ; S07 : 105 → 43,5 s ✓ ; S10 : 100 → 41,5 s ✓ (11/13 exacts ; S08/S11 réalignés sur l'audio réel, écarts durée audio/scène ≤ 1,61 s partout).
- **Ingénierie** : 13/13 dossiers `scenes/Sxx-*` avec `scene.json` valide + `preview.md` + commandes de rendu exécutables ; code Remotion/Manim présent ; structure Hook→Objectifs→Chapitres→Quiz→Synthèse→Outro respectée.

## Statistiques par axe

| Axe | Résultat | Détail |
|---|---|---|
| Exactitude scientifique | 92 % (12/13) | Seul écart : unités S05 (B5). Tous les faits F01–F12 énoncés sont exacts |
| Langue et direction | 92 % (12/13) | LTR fr partout ; 2 éléments rendus > 12 mots (S02, S11) |
| Timing | 77 % (10/13) | `validate.py` PASS + durées OK, mais révélations clés désynchronisées en S05/S07/S09 (B1–B4) |
| Visuel | 77 % (10/13) | Chevauchement S09, « 1,959 » S02, libellés clusters S08 |
| Ingénierie | 100 % (13/13) | scene.json/preview/commandes complets |

## Trois points à regarder de vos yeux avant publication

1. **S05 à 21,7 s** (still f650 joint à la méthode) : la voix vient de dire « prédit : chien » alors que l'écran montre encore « ? » — c'est le défaut le plus visible pour un élève.
2. **Fin de S09** (still f1150) : le bandeau du bas est masqué par le LowerThird pendant les 7 dernières secondes.
3. **S07 à 27 s** : écouter « Sa pente représente… » en regardant l'écran — l'annotation de la pente a déjà disparu.

> Après corrections B1–B5 (retiming + unités, sans toucher au script ni à la voix), relancer `/review` pour décision « مقبول ». Aucun autre blocage : le contenu, la voix et la structure sont validés.

---

## Re-revue du 2026-12-12 — vérification des corrections B1–B5 et des mineurs

**Méthode** : mêmes preuves que la revue initiale — stills frais régénérés aux frames critiques (S05 f650/f850, S09 f700/f1150, S02 f450, S08 f700, S11 f390/f500) + frames Manim S07 extraites du nouveau rendu (43,40 s, postérieur au `scene.py` corrigé) aux timestamps t24/t27/t33/t35/t38, confrontées aux word-timings de `voice.json`. `validate.py --all` : **PASS 21/21 fichiers** ; `brief.json` régénéré (`stale: false`). Aucun fichier du cours modifié par le reviewer (frames en dossier temporaire uniquement).

| # | Correction | Verdict | Preuve (frame / timing) |
|---|---|---|---|
| B1 | S05 prédiction (`predT` 620 f, flèche 600 f) | ✅ **Levée** | Still f650 (21,7 s) : carte « PRÉDICTION — Chien, pour taille 105 · poids 140 » pleinement visible, juste après « prédit : chien » (20,6–21,5 s). Le « ? » subsistant dans la cellule Classe du tableau est **acceptable** : c'est la donnée d'entrée inconnue (conforme au storyboard « 105/140/? »), la sortie du modèle est affichée dans la carte dédiée — aucune ambiguïté |
| B2 | S05 FormulaCard (700 f) + boîte régression (795 f) | ✅ **Levée** | Still f850 (28,3 s) : les deux éléments présents. FormulaCard dès 23,3 s pendant « features… cible » (21,8–26,2 s) ; boîte « En régression » à 26,5 s pour la phrase dite à 26,4 s (787 f) — synchro à la frame près |
| B3 | S09 ellipses (totaux 520/550 f) + fade-out du texte bas (900 f) | ✅ **Levée** | Still f700 (23,3 s) : les deux ellipses du panneau droit sont présentes (voix « clusters » à 516 f / 17,2 s). Still f1150 (38,3 s) : LowerThird visible, texte « Même données, questions différentes » **entièrement disparu avant** son arrivée — plus aucun masquage/chevauchement |
| B4 | S07 pente (FadeIn 25,5 s → FadeOut ~30,8 s), projection/prix (31,6→35,0 s) | ✅ **Levée** | t24 : pas d'annotation (correct) ; **t27 : « pente = prix par m² supplémentaire » visible** pour « pente » dit à 26,85 s, toujours visible à t29 ; t33 : projection en cours sans le chiffre (pas de spoiler) ; **t35 : « ≈ 288 000 € » révélé sur la phrase** (« 288 » à 35,37 s ; « 105 » à 32,88 s pendant la montée). Texte de clôture visible dès t38, ~1 s après le début de sa phrase (mot « nombre » à 37,5 s pendant son apparition) : **acceptable**, en phase avec le mot-clé. Durée fichier 43,40 s vs storyboard 43,5 s (Δ 0,1 s) ; toujours aucune équation affichée |
| B5 | S05 en-têtes sans unités | ✅ **Levée** | Stills f650/f850 : « TAILLE / POIDS / CLASSE » seuls, cohérents avec S06/S09 ; plus d'unités inventées |
| Mineur | S02 « 1959 » sans séparateur (`groupThousands={false}`) | ✅ Levée | Still f450 : « **1959** » sans virgule, sous « Arthur Samuel — jeu de dames » |
| Mineur | S08 libellés « Cluster 1/2 » | ✅ Levée | Still f700 : « Cluster 1 » et « Cluster 2 » affichés au-dessus des deux ellipses |
| Mineur | S11 explication raccourcie + timer 15 s réelles (60→510 f) + storyboard aligné orange | ✅ Levée | Still f500 : carte B en liseré orange-thème, explication « Le prix est un nombre continu, pas une classe. » (**9 mots** ≤ 12) ; still f390 : anneau à 5 s à 13,0 s (compte réel depuis l'apparition à 2,0 s), révélation inchangée à 425 f sur « C'est la régression » (13,4 s) ; texte du storyboard S11 désormais « liseré orange (#FF6B2B…) » — aligné |
| Mineur | F11 complété (5 couples source p.13) | ✅ Levée | `lesson.json` F11 énonce désormais (92,133,Chat), (105,170,Chien), (87,135,Chat), (103,155,Chien), (107,150,Chien) — identiques à l'écran S05/S06 ; `validate.py` lesson.json PASS. (L'énoncé EN reste générique : sans enjeu, la leçon est en fr) |
| — | État global annoncé (validate --all, 13/13 previewed) | ✅ Confirmé | `validate.py --all` relancé par le reviewer : PASS 21/21, 0 warning ; `brief.json` `stale: false`, 13 scènes, 463,0 s |

**Aucune régression détectée** aux frames contrôlées : pas de chevauchement nouveau (S09 nettoyé), pas de révélation anticipée excessive (S07 t33 sans chiffre), textes ≤ 12 mots confirmés sur les éléments corrigés (S11 : 9 mots).

### Statistiques mises à jour (après corrections)

| Axe | Avant | Après re-revue |
|---|---|---|
| Exactitude scientifique | 92 % | **100 %** (B5 levée, F11 tracé) |
| Langue et direction | 92 % | **100 %** sur les éléments contrôlés (S11 ≤ 12 mots ; direction LTR inchangée) |
| Timing | 77 % | **100 %** sur les révélations clés contrôlées (B1–B4 levées aux preuves ci-dessus) |
| Visuel | 77 % | **100 %** sur les points contrôlés (chevauchement S09, « 1,959 », libellés S08 levés) |
| Ingénierie | 100 % | **100 %** (21/21 PASS, brief à jour) |

### Décision finale (re-revue)

> **مقبول** — toutes les corrections bloquantes B1–B5 et les mineurs traités sont vérifiées sur preuves ; le cours `les-fondations-du-machine-learning` est **accepté** et peut passer au rendu final (puis concat/mastering selon le pipeline, avec la vigilance déjà notée sur l'écart audio S12 de 1,54 s au moment du concat).
