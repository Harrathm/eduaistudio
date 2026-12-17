# Prévisualisation — S05 : Test de l'argile

## Scène

- **ID** : S05 — `la-structure-du-sol-s05-diagram`
- **Titre** : اختبار الطين (onScreenText AR : « الطين: عجينة بلاستيكية مع الماء »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s05-diagram`

## Continuité (storyboard S05)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | التعرف على الطين كمادة معدنية ناعمة |
| `scientific_concepts` | ["الطين", "العجينة البلاستيكية"] |
| `factsUsed` | ["F03"] |
| `incoming_context` | الرمل identified كmetallic solid (reçu de S04) |
| `outgoing_context` | الطين identified كmetallic solid ناعم (transmis à S06) |
| `transitions.in` | cut — du sable à l'argile |
| `transitions.out` | cut — de l'argile à l'humus |
| `visual_continuity_in` | اللوحة الزجاجية |
| `visual_continuity_out` | عينة التربة |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| DiagramLabel « الطين: عجينة بلاستيكية مع الماء » | 10 | 50 | Titre 72 px, Orange 100 (un seul accent fort), dir="rtl" |
| DiagramLabel « إضافة الماء إلى الطين » | 10 | 46 | Label 38 px, dir="rtl" |
| MicroCamera zoom | 0 | 6 | zoom ≤ 110% (`MOTION.zoomMax`) |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S05-diagram/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S05 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100 (`COLORS.bg.deep`), dir="rtl" |
| `DiagramLabel` | Labels du diagramme, texte arabe RTL |
| `MicroCamera` | Loupe sur détail, zoom ≤ 110% |
| `TransitionStack` | Cut in (0→6) + cut out (174→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Stagger 6 images
- ✅ Un seul accent Orange 100 par écran
- ✅ Durée 180 images (6,0 s) — plan 3 « Chapitre 1 — Mise en contexte & Vocabulaire »
- ✅ MicroCamera zoom ≤ 110%
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier le zoom MicroCamera ≤ 110%
- Confirmer les transitions cut entre scènes de test