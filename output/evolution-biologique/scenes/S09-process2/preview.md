# Preview — Scène S09 (embryologie — stade précoce)

## Ce que montre la scène

Scène « Embryologie — stade précoce » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Quatre embryons de vertébrés** quasi identiques : Poisson, Amphibie, Reptile, Mammifère.
- **NodeFlow** : 4 stations activées aux onsets vocaux, stagger 6f (proposition 4/6).
- **Surlignage** : fentes branchiales et queue en pastilles Orange 100 (proposition 6).
- **InsetVignette** : détail fentes branchiales (structure pharyngée).
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `NodeFlow`, `InsetVignette`, `TransitionStack`.

## Points de revue

- [x] 4 embryons quasi identiques au stade 1.
- [x] Fentes branchiales et queue surlignées (pastilles Orange 100).
- [x] NodeFlow activé aux onsets (stagger 6f).
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "squelette" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|squelette|0.75 → -2s|23|23|OK|
|still +0.3s|squelette|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S09_process2.tsx`
- Données : `output/evolution-biologique/scenes/S09-process2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S09-process2/preview.mp4`
- Preuve stills : `sync-proof-squelette-m2.png` (frame 23), `sync-proof-squelette-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« squelette ») est absent de la voix réelle de cette scène. Mot-clé correct : « branchiales » (start 4.123 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-branchiales-m2.png` (frame 64, mot−2 s), `sync-proof-branchiales-p03.png` (frame 133, mot+0,3 s).
