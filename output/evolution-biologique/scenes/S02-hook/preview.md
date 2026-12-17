# Preview — Scène S02 (accroche — ancêtre commun)

## Ce que montre la scène

Scène d'accroche de la leçon « Évolution biologique » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

- **Fond** : Navy 100 plat (`#0D1B2A`), sans ombre, sans halo, sans dégradé décoratif.
- **Filigrane arbre phylogénétique** : ancêtre commun (pastille Orange 100, branches en Orange 100 à 10 % opacité), présent de S02 à la conclusion (proposition 1).
- **Badge** : « Programme Officiel Tunisien » (Navy 85, filet Orange 30, fanion Orange 100) en tête de colonne.
- **Question** : « L'homme, le chien, la poule : ancêtre commun ? » en KineticTitle cascade blanc 72 px souligné Orange 100.
- **Personnages** : duo enseignante-élève en cluster latéral + bulle tuteur IA « Ancêtre commun ? ».
- **Chiffre clé** : 3 espèces nommées, chiffre Orange 60.
- **Direction** : LTR (langue du cours = français), `SceneShell(dir="ltr")`.
- **Durée** : 180 images (6,0 s).
- **Transitions** : `transitions.in = fade`, `transitions.out = fade` via `TransitionStack`.

## Composants réutilisés (bibliothèque)

`SceneShell`, `HexLattice`, `BadgePanel`, `KineticTitle`, `Characters`, `ChatBubbles`, `TransitionStack` — tous issus de `src/components/` et configurés exclusivement via `src/theme.ts` (aucune couleur/durée/littéral en dur).

## Points de revue

- [x] BadgePanel centré et lisible (Navy 85 + filet Orange 30).
- [x] KineticTitle en cascade avec écart 6 images (stagger officiel).
- [x] Filigrane arbre ≤ 15 % d'opacité, ne concurrence pas le texte.
- [x] Aucun halo/dégradé/ombre décorative (anti-slop v3.8).
- [x] Durée 180 images (6,0 s) dans les bornes scène (min 2,5 s / max 6 s).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Ancêtre" at start 0.75s, onset frame 23 matches KineticTitle cascade start within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|Ancêtre|0.75 → -2s|23|23|OK|
|still +0.3s|Ancêtre|0.75 +0.3s|38|38|OK|

*frame calculée: round((0.75 - 0.5) × 30) = 23*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S02_hook.tsx`
- Données : `output/evolution-biologique/scenes/S02-hook/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S02-hook/preview.mp4` (frames 0–179, scale 0.5)
- Image témoin : (frame mid)
- Preuve stills : `sync-proof-Ancêtre-m2.png` (frame 23), `sync-proof-Ancêtre-p03.png` (frame 38)
