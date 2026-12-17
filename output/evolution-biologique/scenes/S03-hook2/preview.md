# Preview — Scène S03 (chiffre clé — membre antérieur)

## Ce que montre la scène

Scène « Chiffre clé — membre antérieur » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun (pastille Orange 100), présent de S02 à la conclusion (proposition 1).
- **Trois membres antérieurs** : Homme, Chat, Baleine alignés (alignés sur la voix — correction revue du 16/12) ; os H, R, C, M, P s'allument en même couleur (Orange 100) par espèce (stagger 6f).
- **MicroCamera** : zoom ≤ 110 % sur le membre humain.
- **DiagramLabel** : « Os homologue » sur l'os H du premier membre.
- **Chiffre clé** : pastille « 3 membres — 1 plan » Orange 100.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `DiagramLabel`, `MicroCamera`, `TransitionStack`.

## Points de revue

- [x] Os H/R/C/M/P allumés en stagger 6f, même couleur par os.
- [x] MicroCamera zoom ≤ 110 % (clampZoom respecté).
- [x] Filigrane arbre ≤ 15 %.
- [x] ≤ 12 mots par élément texte (R5 OK).
- [x] Durée 180 images (6,0 s) ≤ plafond générique (90 images pour générique, 180 pour scène standard).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "membre" at start 0.75s, onset frame 23 matches KineticTitle cascade start within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|membre|0.75 → -2s|23|23|OK|
|still +0.3s|membre|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S03_hook.tsx`
- Données : `output/evolution-biologique/scenes/S03-hook2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S03-hook2/preview.mp4`
- Preuve stills : `sync-proof-membre-m2.png` (frame 23), `sync-proof-membre-p03.png` (frame 38)
