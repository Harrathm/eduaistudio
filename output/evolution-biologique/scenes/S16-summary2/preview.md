# Preview — Scène S16 (synthèse — points clés (2))

## Ce que montre la scène

Scène « Synthèse — points clés (2) » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Code par argument** (proposition 2) : LowerThird segmenté (synthèse = 2/3).
- **ChipRow** : 3 puces (embryons apparentés, biologie moléculaire, parenté des espèces), stagger 6f (délais [0, 6, 12]).
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `ChipRow`, `TransitionStack`.

## Points de revue

- [x] ChipRow 3 puces suite de synthèse.
- [x] Stagger 6f via delays [0, 6, 12].
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S16_summary2.tsx`
- Données : `output/evolution-biologique/scenes/S16-summary2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S16-summary2/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "parenté" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|parenté|0.75 → -2s|23|23|OK|
|still +0.3s|parenté|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S16_summary2.tsx`
- Données : `output/evolution-biologique/scenes/S16-summary2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S16-summary2/preview.mp4`
- Preuve stills : `sync-proof-parenté-m2.png` (frame 23), `sync-proof-parenté-p03.png` (frame 38)
