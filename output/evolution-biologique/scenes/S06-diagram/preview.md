# Preview — Scène S06 (membre antérieur — organes homologues)

## Ce que montre la scène

Scène « Membre antérieur — organes homologues » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Quatre squelettes superposés** : Homme, Chat, Oiseau, Baleine.
- **Surlignage séquentiel des os H/R/C/M/P** (proposition 5) : même couleur par os (Orange 100), stagger 6f sur les 4 membres antérieurs.
- **MicroCamera** : zoom ≤ 110 % sur le membre humain.
- **DiagramLabel** : « Os homologue » / « Humerus ».
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `DiagramLabel`, `MicroCamera`, `TransitionStack`.

## Points de revue

- [x] Os H/R/C/M/P surlignés séquentiellement (stagger 6f).
- [x] Même couleur par os à travers les 4 espèces.
- [x] MicroCamera zoom ≤ 110 %.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S06_diagram.tsx`
- Données : `output/evolution-biologique/scenes/S06-diagram/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S06-diagram/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "membre" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|membre|0.75 → -2s|23|23|OK|
|still +0.3s|membre|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S06_diagram.tsx`
- Données : `output/evolution-biologique/scenes/S06-diagram/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S06-diagram/preview.mp4`
- Preuve stills : `sync-proof-membre-m2.png` (frame 23), `sync-proof-membre-p03.png` (frame 38)
