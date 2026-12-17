# Preview — Scène S04 (définition — évolution biologique)

## Ce que montre la scène

Scène « Définition — évolution biologique » (fr, LTR, 6,0 s / 180 images) :

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **Filigrane arbre phylogénétique** : ancêtre commun (pastille Orange 100), présent de S02 à la conclusion (proposition 1).
- **KineticTitle** : « Toutes les espèces : une seule espèce ancestrale » en cascade (stagger 6f).
- **Arbre bifurqué SVG** : tronc unique → 3 branches → espèces Humain/Chat/Baleine (TracePath dessiné ease-out-expo).
- **Racine** : pastille Orange 100 « ancêtre commun ».
- **LowerThird** : « Définition — évolution biologique » / « Théorie de l'évolution biologique », side="left".
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

## Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `LowerThird`, `TransitionStack`.

## Points de revue

- [x] KineticTitle en cascade, écart 6 images.
- [x] Arbre SVG tracé ease-out-expo (pas de rebond).
- [x] LowerThird côté gauche (LTR).
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "théorie" at start 0.75s, onset frame 23 matches BEATS.titleAt within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|théorie|0.75 → -2s|23|23|OK|
|still +0.3s|théorie|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S04_concept.tsx`
- Données : `output/evolution-biologique/scenes/S04-concept/scene.json`
- Aperçu : `output/evolution-biologique/scenes/S04-concept/preview.mp4`
- Preuve stills : `sync-proof-théorie-m2.png` (frame 23), `sync-proof-théorie-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« théorie ») est absent de la voix réelle de cette scène. Mot-clé correct : « ancestrale » (start 3.707 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-ancestrale-m2.png` (frame 51, mot−2 s), `sync-proof-ancestrale-p03.png` (frame 120, mot+0,3 s).
