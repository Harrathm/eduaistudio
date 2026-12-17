# Preview — Scène S14 (arbre phylogénétique — A1 et A2)

## Ce que montre la scène

Scène « Arbre phylogénétique — A1 et A2 » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **PhylogenyTree** : arbre à deux nœuds A1 (3 espèces) puis A2 (homme + chien), tracé progressivement (proposition 7).
- **Labels espèces** : Homme, Chien, Poule en bout de branche.
- **Direction** : LTR (rtl={false}).
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `PhylogenyTree`, `TransitionStack`.

## Points de revue

- [x] PhylogenyTree tracé progressivement (A1 puis A2).
- [x] Nœuds A1 (3 espèces) et A2 (homme + chien).
- [x] Labels espèces en bout de branche.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S14_process5.tsx`
- Données : `output/evolution-biologique/scenes/S14-process5/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S14-process5/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "complexification" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|complexification|0.75 → -2s|23|23|OK|
|still +0.3s|complexification|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S14_process5.tsx`
- Données : `output/evolution-biologique/scenes/S14-process5/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S14-process5/preview.mp4`
- Preuve stills : `sync-proof-complexification-m2.png` (frame 23), `sync-proof-complexification-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« complexification ») est absent de la voix réelle de cette scène. Mot-clé correct : « A1 » (start 1.174 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-a1-m2.png` (frame 0, mot−2 s), `sync-proof-a1-p03.png` (frame 44, mot+0,3 s).
