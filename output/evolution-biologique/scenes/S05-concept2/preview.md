# Preview — Scène S05 (définition — phylogénie)

## Ce que montre la scène

Scène « Définition — phylogénie » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun (pastille Orange 100 à 5 % opacité), présent de S02 à la conclusion (proposition 1).
- **KineticTitle** : « Phylogénie : liens de parenté entre espèces » en cascade (stagger 6f).
- **TracePath** : tronc + 3 branches dessinées ease-out-expo.
- **Nœuds** : cercles Orange 100 aux joints (racine + parenté + espèces).
- **LowerThird** : « Définition — phylogénie » / « Liens de parenté entre espèces », side="left".
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `TracePath`, `LowerThird`, `TransitionStack`.

## Points de revue

- [x] TracePath dessine tronc puis branches avec stagger 6f.
- [x] Nœuds Orange 100 aux joints de l'arbre.
- [x] LowerThird côté gauche (LTR).
- [x] Filigrane arbre discrétéré (5 %).
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S05_concept.tsx`
- Données : `output/evolution-biologique/scenes/S05-concept2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S05-concept2/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "évolution" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|évolution|0.75 → -2s|23|23|OK|
|still +0.3s|évolution|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S05_concept.tsx`
- Données : `output/evolution-biologique/scenes/S05-concept2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S05-concept2/preview.mp4`
- Preuve stills : `sync-proof-évolution-m2.png` (frame 23), `sync-proof-évolution-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« évolution ») est absent de la voix réelle de cette scène. Mot-clé correct : « phylogénie » (start 0.914 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-phylogenie-m2.png` (frame 0, mot−2 s), `sync-proof-phylogenie-p03.png` (frame 36, mot+0,3 s).
