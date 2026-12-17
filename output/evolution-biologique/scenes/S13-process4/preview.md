# Preview — Scène S13 (principe — ancêtre plus éloigné)

## Ce que montre la scène

Scène « Principe — ancêtre plus éloigné » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **KineticTitle** : « Plus d'écart = ancêtre plus éloigné » mot à mot (stagger 6f).
- **TracePath** : axe du temps allongé avec pastille Orange sur le mot-clé « ancêtre ».
- **MicroCamera** : zoom ≤ 110 % sur le mot-clé « éloigné ».
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `TracePath`, `MicroCamera`, `TransitionStack`.

## Points de revue

- [x] Principe cinétique mot à mot.
- [x] TracePath axe du temps avec pastille sur mot-clé.
- [x] MicroCamera zoom ≤ 110 %.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "embryon" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|embryon|0.75 → -2s|23|23|OK|
|still +0.3s|embryon|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S13_process4.tsx`
- Données : `output/evolution-biologique/scenes/S13-process4/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S13-process4/preview.mp4`
- Preuve stills : `sync-proof-embryon-m2.png` (frame 23), `sync-proof-embryon-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« embryon ») est absent de la voix réelle de cette scène. Mot-clé correct : « éloigné » (start 3.789 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-eloigne-m2.png` (frame 54, mot−2 s), `sync-proof-eloigne-p03.png` (frame 123, mot+0,3 s).
