# Prévisualisation — S03 : Observation du sol brut

## Scène

- **ID** : S03 — `la-structure-du-sol-s03-concept`
- **Titre** : ملاحظة التربة الخام (onScreenText AR : « عينة التربة: مزيج من مواد »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s03-concept`

## Continuité (storyboard S03)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | ملاحظة التربة كمزيجheterogeneous |
| `scientific_concepts` | ["التربة", "المواد"] |
| `factsUsed` | ["F01"] |
| `incoming_context` | عينة التربة كعنصر دراسي (reçu de S02) |
| `outgoing_context` | عينة جاهزة للاختبارات (transmis à S04) |
| `transitions.in` | slide — de la question à l'observation |
| `transitions.out` | cut — de l'observation au test du sable |
| `visual_continuity_in` | عينة التربة |
| `visual_continuity_out` | عينة التربة |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| NodeFlow 4 éléments | 10 | 50 | Stagger 6, ease-out-expo |
| MicroCamera zoom | 0 | 6 | zoom ≤ 110% (`MOTION.zoomMax`) |
| InsetVignette « عينة التربة: مزيج من مواد » | 10 | 50 | Titre 72 px, Orange 100 |
| Transition in (slide) | 0 | 8 | Panneau qui entre depuis la droite (RTL) |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S03-concept/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S03 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `NodeFlow` | 4 éléments activés en stagger 6 |
| `InsetVignette` | Détail de l'écosystème tunisien |
| `MicroCamera` | Loupe sur détail, zoom ≤ 110% |
| `TransitionStack` | Slide in (0→8) + cut out (174→180) |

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
- Vérifier que les 4 éléments NodeFlow apparaissent avec stagger 6
- Vérifier que le zoom MicroCamera ne dépasse pas 110%
- Confirmer la transition slide-in depuis S02