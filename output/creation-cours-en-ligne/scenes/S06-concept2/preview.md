# Preview — Scène S06 (concept2)

## Ce que montre la scène

Concept « Synchrone vs asynchrone » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Synchrone / asynchrone : deux modalités » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Comparaison** : ComparisonSplit deux colonnes :
  - gauche « Synchrone » (icône horloge `clock`) + point « Enseignant et apprenants ensemble, en direct » ;
  - droite « Asynchrone » (icône `layers`, remplacement de `calendar` absente du kiosque — écart noté) + point « Chacun avance à son rythme, différé » ;
  - centre « Modalités », flèche Orange 100 entre les deux.
- **Icônes d'appui** : `clock` + `layers` (statiques, en dessous).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - ComparisonSplit : colonnes gauche puis droite, décalage 6 images ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `ComparisonSplit`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les deux colonnes avec leurs icônes et le texte centré « Modalités ».
- Vérifier l'absence de 404 sur les icônes (calendar → layers).
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `calendar` absente du kiosque → `layers` (respect du rendu, pas de 404).

## Note obligatoire

**sync-check completed**: recalé — panneau « Asynchrone » retardé à la frame 93 (mot à 3,598 s ; onset cible round((3,598 − 0,5) × 30) = 93) via la prop `delayB` de ComparisonSplit ; « Synchrone » dès la frame 10 (mot à 0,750 s). Dernier mot « rythme » terminé à 5,946 s < 6,0 s : aucun dépassement (les 6,70 s audio incluent le silence terminal). La section précédente (mot « robuste ») était une copie erronée de S12 — corrigée le 15/12.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | Asynchrone | 3.598 → -2s | 48 | recalé |
| still +0.3s | Asynchrone | 3.598 +0.3s | 117 | recalé |

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S06_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S06-concept2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S06-concept2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S06-concept2/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-asynchrone-m2.png` (frame 48, à 3,598s − 2s), `sync-proof-asynchrone-p03.png` (frame 117, à 3,598s + 0,3s)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S06_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S06-concept2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S06-concept2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S06-concept2/preview-still-mid.png` (frame 90)
