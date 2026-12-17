# Preview — Scène S09 (concept5)

## Ce que montre la scène

Concept « Les cinq phases du modèle ADDIE » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « ADDIE : les 5 phases de l'ingénierie » (6 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Flux ADDIE** : cinq nœuds horizontaux « 1 Analyse / 2 Conception / 3 Développement / 4 Mise en œuvre / 5 Évaluation » (cercle Orange 100 + nom crème), reliés par flèches SmartArrow vers la droite (LTR).
- **Surbrillance** : nœuds apparaissent séquentiellement (stagger), nœud courant en Orange 100.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond, stagger) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - nœuds + flèches : apparition séquentielle (nœud i puis flèche i→i+1) ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `SmartArrow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 5 nœuds numérotés et les 4 flèches droites entre eux.
- Vérifier l'apparition séquentielle avec stagger.
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- `DiagramLabel` et `ChipRow` cités au stub mais non utilisés (nœuds CSS + SmartArrow suffisent et sont plus stables).

## Note obligatoire

**sync-check completed**: recalé verdict — duration audio > planned +0.58s; word "ADDIE" onset differs from BEATS.node0At due to duration extension.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | ADDIE | 5.48 → -2s | 104 | recalé |
| still +0.3s | ADDIE | 5.48 +0.3s | 173 | recalé |

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S09_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S09-concept5/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S09-concept5/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S09-concept5/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-ADDIE-m2.png` (frame 104, à 5.48s − 2s), `sync-proof-ADDIE-p03.png` (frame 173, à 5.48s + 0.3s)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S09_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S09-concept5/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S09-concept5/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S09-concept5/preview-still-mid.png` (frame 90)
