# Prévisualisation — S12 : Synthèse finale

## Scène

- **ID** : S12 — `la-structure-du-sol-s12-summary`
- **Titre** : تركيبة نهائية (onScreenText AR : « التربة: 5 مكونات قابلة للاختبار »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s12-summary`

## Continuité (storyboard S12)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | تذكّر 5 composantes التربة |
| `scientific_concepts` | ["التربة", "الرمل", "الطين", "الهوموس", "الأملاح", "الماء", "الهواء"] |
| `factsUsed` | [] |
| `incoming_context` | الطين più retentif من الرمل، كل الخصائص مقارنة (reçu de S11) |
| `outgoing_context` | التربة = 5 composantes، كل компонент identifiable (transmis à S13) |
| `transitions.in` | fade — de la comparaison à la synthèse |
| `transitions.out` | fade — de la synthèse à la conclusion |
| `visual_continuity_in` | بطاقة ملخص |
| `visual_continuity_out` | الخلفية البحرية |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| ChipRow 5 composants | 10 | 50 | Une puce à la fois, ease-out-expo |
| Titre « التربة: 5 composantes » | 10 | 50 | Titre 72 px, Orange 100 |
| Transition in (fade) | 0 | 8 | Voile Navy qui se lève |
| Transition out (fade) | 172 | 180 | Voile Navy qui descend |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S12-summary/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S12 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `ChipRow` | 5 puces affichées successivement |
| `TransitionStack` | Fade in (0→8) + fade out (172→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Stagger 6 images
- ✅ Un seul accent Orange 100 par écran
- ✅ Durée 180 images (6,0 s) — plan 5 « Synthèse — Ce qu'il faut retenir »
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier que les 5 puces ChipRow apparaissent successivement
- Confirmer les transitions fade vers S13