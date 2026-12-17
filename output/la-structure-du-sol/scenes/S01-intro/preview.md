# Prévisualisation — S01 : Générique d'ouverture

## Scène
- **ID** : S01 — `la-structure-du-sol-s01-intro`
- **Titre** : مقدمة العلامة (onScreenText AR : « البنية والتربة »)
- **Durée** : 3,0 s = 90 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| Trame hexagonale (`HexLattice`) | 0 | 8 | Apparition ease-out-expo, opacité max 10 % |
| Trame hexagonale — effacement | 34 | 52 | Disparition en 18 images |
| Tracé circuit (`Circuit`) | 6 | 30 | Dessin ease-out-expo, flux RTL (droite → gauche) |
| Nœuds du circuit | 6, 12, 18, 24, 30 | — | Allumage un par un, écart STAGGER = 6 |
| Dernier nœud (Orange 100) | 30 | — | Sur la coiffe de diplômé (icône `graduation-cap`) |
| Logotype EDUAI Learning | 22 | 30 | Fondu (`logo-white.png`), sans halo ni pulsation |
| Titre `KineticTitle` | 42 | 54 | Cascade « البنية والتربة », wordStagger = 6, dir="rtl" |
| Transition in (fade) | 0 | 8 | Voile Navy qui se lève |
| Transition out (fade) | 82 | 90 | Fondu de sortie propre |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S01-intro/preview.mp4` (7,4 kB)

## Composants utilisés

| Composant | Rôle dans S01 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100 (`COLORS.bg.deep`), dir="rtl", pas de chapitre, pas de logo-watermark, pas de barre de progression |
| `HexLattice` | Trame hexagonale discrète (maxOpacity 0,10), apparaît puis s'efface |
| `Circuit` | Tracé SVG illuminé nœud par nœud, dernier nœud Orange 100 (`domainColor("biology")`) |
| `Icon` | Coiffe de diplômé (`graduation-cap`), statique, blanc sur Navy |
| `KineticTitle` | Titre « البنية والتربة » en cascade, align.center, dir="rtl" |
| `TransitionStack` | Fade in (0→8) + fade out (82→90) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — tout provient de `theme.ts` (`COLORS`, `domainColor`, `EASING`, `DUR`, `STAGGER`, `TEXT_SIZES`, `SPACING`)
- ✅ `direction: rtl` pour l'arabe (`SceneShell.dir="rtl"`, `KineticTitle.dir="rtl"`)
- ✅ Aucun halo, aucune pulsation, aucun dégradé décoratif (anti-slop v3.8)
- ✅ Easing unique : `ease-out-expo` (`EASING` depuis `theme.ts`)
- ✅ Stagger 6 images entre éléments successifs (`STAGGER`)
- ✅ Durée ≤ 90 images (3 s) — plan 1 « Générique d'ouverture »
- ✅ Logotype officiel `assets/brand/logo-white.png` posé net, jamais reconstruit par script
- ✅ Aucune couleur littérale (`#FF6B2B`, `#0D1B2A`…) dans le code

## À reviewer

- Vérifier que le dernier nœud Orange 100 coïncide visuellement avec la coiffe de diplômé (position `left: 31.8%, top: 80.9%` calculée pour un écran 1920×1080)
- Confirmer la lecture RTL du titre « البنية والتربة » (mot de droite à gauche)
- Le fond Navy 100 reste fixe (contrainte de continuité visuelle avec S02)
