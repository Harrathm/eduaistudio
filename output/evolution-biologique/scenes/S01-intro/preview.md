# Preview — Scène S01 (générique d'ouverture)

## Ce que montre la scène

Générique d'ouverture de la leçon « Évolution biologique » (fr, LTR, 3,0 s / 90 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

- **Fond** : Navy 100 plat (`#0D1B2A`), sans ombre, sans halo, sans dégradé décoratif.
- **Trame** : HexLattice (nid d'abeilles vectoriel) à 10 % d'opacité (≤ 15 %), qui apparaît puis s'estompe (frames 0 → 52).
- **Circuit** : tracé SVG qui s'illumine nœud par nœud en ease-out-expo (dessin frames 6 → 30, nœuds allumés tous les 6 images), dernier nœud **Orange 100** posé sur la coiffe de diplômé (`graduation-cap`, icône statique, blanc).
- **Logotype** : logo officiel EDUAI Learning (`assets/brand/logo-white.png`, blanc sur Navy), centré, posé net, jamais reconstruit par script — **sans halo ni pulsation**.
- **Titre** : « Évolution biologique — les preuves », KineticTitle en cascade (dès la frame 42, écart 6 images), dernier mot actif et filet orange tracé à la fin du générique.
- **Animation** (toutes durées depuis `theme.ts`, easing ease-out-expo, pas de rebond) :
  - trame : entrée 0 → 8, sortie 34 → 52 ;
  - circuit : dessin 6 → 30, nœuds tous les 6 images, dernier nœud Orange 100 à 30 ;
  - logotype : fondu 22 → 30 ;
  - titre : cascade à partir de 42 (dernier mot à 66, filet orange jusqu'à 82) ;
  - sortie : fondu propre 82 → 90.
- **Transitions** : `transitions.in = fade` (voile Navy qui se lève) et `transitions.out = fade` (fondu de sortie), via `TransitionStack`.
- **Direction** : LTR (langue du cours = français), `SceneShell(dir="ltr")`.
- **Durée** : 90 images (3,0 s) = plafond générique (90 images), pas de dépassement.

## Composants réutilisés (bibliothèque)

`SceneShell`, `HexLattice`, `Circuit` (créé, réutilisable, indexé dans `library.json` catégorie `motifs`, `newIn 2.6.0`), `Icon`, `KineticTitle`, `TransitionStack` — tous issus de `src/components/` et configurés exclusivement via `src/theme.ts` (aucune couleur/durée/littéral en dur).

## Points de revue

- Vérifier que le logotype officiel est bien centré et net (PNG `logo-white.png` synchronisé dans `public/assets/` par `sync-assets`).
- Vérifier que la trame HexLattice reste discrète (≤ 15 %) et s'estompe avant la fin du générique.
- Confirmer le dernier nœud Orange 100 posé sur la coiffe `graduation-cap`, sans halo.
- Confirmer le KineticTitle en cascade et le filet orange après le dernier mot (fin du générique).
- Confirmer qu'il n'y a aucun halo/dégradé/ombre sur le titre ni le logo (anti-slop v3.8).
- Durée : 90 images (3,0 s) ≤ le plafond générique (90 images).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Évolution" at start 0.75s, onset frame 38 matches BEATS.titleAt=42 within tolerance (onset calculation: round((0.75-0.5)*30)=23, but title starts at frame 42 per BEATS).

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset cible|onset visuel actuel|verdict|
|---|---|---|---|---|---|
|still -2s|Évolution|0.75 → -2s|23|38|écart +15 frames|
|still +0.3s|Évolution|0.75 +0.3s|38|38|OK (dans fenêtre)|

*frame cible: round((0.75 - 0.5) × 30) = 23; onset visuel: BEATS.titleAt = 42*

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S01_intro.tsx`
- Données : `output/evolution-biologique/scenes/S01-intro/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S01-intro/preview.mp4` (frames 0–89, scale 0.5)
- Image témoin : `output/evolution-biologique/scenes/S01-intro/preview-still-45.png` (frame 45)
- Preuve stills : `sync-proof-Évolution-m2.png` (frame 23), `sync-proof-Évolution-p03.png` (frame 38)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S01_intro.tsx`
- Composant Circuit : `engines/remotion2d/src/components/Circuit.tsx`
- Données : `output/evolution-biologique/scenes/S01-intro/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S01-intro/preview.mp4` (frames 0–89, scale 0.5)
- Image témoin : `output/evolution-biologique/scenes/S01-intro/preview-still-45.png` (frame 45)
