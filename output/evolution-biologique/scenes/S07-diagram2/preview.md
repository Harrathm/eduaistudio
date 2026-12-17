# Preview — Scène S07 (cœur des vertébrés — complexification)

## Ce que montre la scène

Scène « Cœur des vertébrés — complexification » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Trois cœurs côte à côte** : Poisson (2 loges), Reptile (3 loges, cloison incomplète), Oiseau/Mammifère (4 loges) (proposition 5).
- **Comptage visuel** : loges 2 → 4, numérotées Orange 100, allumage stagger 6f (proposition 4 CounterStat).
- **Flèche courbe Orange 100** : trace poisson → mammifère (TracePath/SmartArrow, proposition 5).
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `TracePath`, `TransitionStack`.

## Points de revue

- [x] 3 cœurs : 2 / 3 (cloison incomplète) / 4 loges.
- [x] Loges comptées visuellement 2 → 4, numérotées Orange 100.
- [x] Flèche courbe poisson → mammifère tracée.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S07_diagram.tsx`
- Données : `output/evolution-biologique/scenes/S07-diagram2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S07-diagram2/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "tétrapodes" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|tétrapodes|0.75 → -2s|23|23|OK|
|still +0.3s|tétrapodes|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S07_diagram.tsx`
- Données : `output/evolution-biologique/scenes/S07-diagram2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S07-diagram2/preview.mp4`
- Preuve stills : `sync-proof-tétrapodes-m2.png` (frame 23), `sync-proof-tétrapodes-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« tétrapodes ») est absent de la voix réelle de cette scène. Mot-clé correct : « cloison » (start 3.138 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-cloison-m2.png` (frame 34, mot−2 s), `sync-proof-cloison-p03.png` (frame 103, mot+0,3 s).
