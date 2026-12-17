# Prévisualisation — S09 : Test de l'air

## Scène

- **ID** : S09 — `la-structure-du-sol-s09-process`
- **Titre** : اختبار الهواء (onScreenText AR : « الهواء: في مسام التربة »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s09-process`

## Continuité (storyboard S09)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | التعرف على الهواء في مسام التربة |
| `scientific_concepts` | ["الهواء", "الفقاعات"] |
| `factsUsed` | ["F06"] |
| `incoming_context` | الأملاح identified كmetallic dissous (reçu de S08) |
| `outgoing_context` | الهواء identified في المسام، كل المكونات identified (transmis à S10) |
| `transitions.in` | cut — des sels à l'air |
| `transitions.out` | zoom — des composants aux propriétés |
| `visual_continuity_in` | أنبوب الاختبار |
| `visual_continuity_out` | التربة في قمع |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| NodeFlow 4 éléments | 10 | 50 | Stagger 6, ease-out-expo |
| MicroCamera zoom | 0 | 6 | zoom ≤ 110% (`MOTION.zoomMax`) |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (zoom) | 174 | 180 | Zoom vers la scène suivante |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S09-process/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S09 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `NodeFlow` | 4 éléments activés en stagger 6 |
| `MicroCamera` | Loupe sur détail, zoom ≤ 110% |
| `TransitionStack` | Cut in (0→6) + zoom out (174→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Stagger 6 images
- ✅ Un seul accent Orange 100 par écran
- ✅ Durée 180 images (6,0 s) — plan 4 « Chapitre 2 — Mécanisme / Démonstration »
- ✅ MicroCamera zoom ≤ 110%
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier que les 4 éléments NodeFlow apparaissent avec stagger 6
- Vérifier que le zoom MicroCamera ne dépasse pas 110%
- Confirmer la transition zoom-out vers S10