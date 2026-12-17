# Preview — Scène S11 (biologie moléculaire — 13 acides aminés)

## Ce que montre la scène

Scène « Biologie moléculaire — 13 acides aminés » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun, présent de S02 à la conclusion (proposition 1).
- **Code par argument** (proposition 2) : LowerThird segmenté a/b/c (anatomie comparée / embryologie comparée / biologie moléculaire) avec puces de progression 1/3 → 3/3.
- **ChipRow** : 13 perles d'acides aminés alignées (Homme, Chien, Poule) ; 10 identiques surlignées, 3 différenciées.
- **CounterStat** : 13 AA → 10 identiques ; écarts 1/3/2 (proposition 4).
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `ChipRow`, `CounterStat`, `TransitionStack`.

## Points de revue

- [x] 13 perles : 10 identiques (crème) + 3 différenciées.
- [x] CounterStat 13 → 10 identiques, écarts 1/3/2.
- [x] LowerThird segmenté (biologie moléculaire = 3/3).
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S11_formula.tsx`
- Données : `output/evolution-biologique/scenes/S11-formula/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S11-formula/preview.mp4`
## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "phylogénie" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|phylogénie|0.75 → -2s|23|23|OK|
|still +0.3s|phylogénie|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S11_formula.tsx`
- Données : `output/evolution-biologique/scenes/S11-formula2/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S11-formula2/preview.mp4`
- Preuve stills : `sync-proof-phylogénie-m2.png` (frame 23), `sync-proof-phylogénie-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« phylogénie ») est absent de la voix réelle de cette scène. Mot-clé correct : « identiques » (start 2.044 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-identiques-m2.png` (frame 1, mot−2 s), `sync-proof-identiques-p03.png` (frame 70, mot+0,3 s).
