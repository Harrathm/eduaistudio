# Prévisualisation — S13 : Conclusion / CTA

## Scène

- **ID** : S13 — `la-structure-du-sol-s13-outro`
- **Titre** : الخاتمة والدعوة (onScreenText AR : « اشترك — EDUAI Learning »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s13-outro`

## Continuité (storyboard S13)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | دعوة للممارسة العملية |
| `scientific_concepts` | [] |
| `factsUsed` | [] |
| `incoming_context` | التربة = 5 composantes، كل компонент identifiable (reçu de S12) |
| `outgoing_context` | "" |
| `transitions.in` | fade — de la synthèse à la conclusion |
| `transitions.out` | none — fin du vidéo |
| `visual_continuity_in` | الخلفية البحرية |
| `visual_continuity_out` | "" |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| CTA pill « اشترك — EDUAI Learning » | 10 | 170 | Orange 100, texte Navy 100, pill radius 999 |
| FooterBand | 10 | 180 | Bandeau inférieur `COLORS.bg.surface` |
| Transition in (fade) | 0 | 8 | Voile Navy qui se lève |
| Transition out (none) | 180 | 180 | Arrêt net |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S13-outro/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S13 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `TransitionStack` | Fade in (0→8), none out |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Un seul accent Orange 100 par écran (CTA pill)
- ✅ Durée 180 images (6,0 s) — plan 6 « Conclusion & Appel à l'action »
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier que le CTA pill est lisible (texte Navy sur Orange 100)
- Confirmer l'arrêt net sans transition de sortie