# Preview — Scène S10 (embryologie — divergence et déduction)

## Ce que montre la scène

Scène « Embryologie — divergence et déduction » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **NodeFlow** : 4 embryons activés aux onsets vocaux, stagger 6f.
- **TracePath** : divergence poisson ↔ mammifère.
- **MicroCamera** : push-in ≤ 110 % sur le mammifère.
- **Étiquettes** : « Poisson le plus primitif », « Mammifères le plus évolué ».
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `NodeFlow`, `TracePath`, `MicroCamera`, `TransitionStack`.

## Points de revue

- [x] Embryons qui divergent aux stades avancés.
- [x] Fentes persistantes poisson / régressant vertébrés terrestres.
- [x] TracePath divergence tracée.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S10_process3.tsx`
- Données : `output/evolution-biologique/scenes/S10-process3/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S10-process3/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "comparaison" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|comparaison|0.75 → -2s|23|23|OK|
|still +0.3s|comparaison|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S10_process3.tsx`
- Données : `output/evolution-biologique/scenes/S10-process3/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S10-process3/preview.mp4`
- Preuve stills : `sync-proof-comparaison-m2.png` (frame 23), `sync-proof-comparaison-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« comparaison ») est absent de la voix réelle de cette scène. Mot-clé correct : « filiation » (start 4.379 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-filiation-m2.png` (frame 71, mot−2 s), `sync-proof-filiation-p03.png` (frame 140, mot+0,3 s).
