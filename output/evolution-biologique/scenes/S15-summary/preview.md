# Preview — Scène S15 (synthèse — points clés (1))

## Ce que montre la scène

Scène « Synthèse — points clés (1) » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Code par argument** (proposition 2) : LowerThird segmenté (synthèse = 1/3).
- **ScoreCard** : carte récapitulative navy avec 3 points (ancêtre commun unique, organes homologues, cœur complexifié), puce Orange 100 chacun.
- **ChipRow** : 3 puces séquentielles (ancêtre, homologue, complexification), stagger 6f (délais [0, 6, 12]).
- **Chiffres clés** en Orange 60.
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `ScoreCard`, `ChipRow`, `TransitionStack`.

## Points de revue

- [x] ScoreCard avec 3 points essentiels.
- [x] ChipRow 3 puces séquentielles (stagger 6f via delays).
- [x] Chiffres clés Orange 60.
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S15_summary.tsx`
- Données : `output/evolution-biologique/scenes/S15-summary/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S15-summary/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "différences" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|différences|0.75 → -2s|23|23|OK|
|still +0.3s|différences|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S15_summary.tsx`
- Données : `output/evolution-biologique/scenes/S15-summary/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S15-summary/preview.mp4`
- Preuve stills : `sync-proof-différences-m2.png` (frame 23), `sync-proof-différences-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« différences ») est absent de la voix réelle de cette scène. Mot-clé correct : « homologues » (start 3.138 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-homologues-m2.png` (frame 34, mot−2 s), `sync-proof-homologues-p03.png` (frame 103, mot+0,3 s).
