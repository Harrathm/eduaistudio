# Rapport de production — Storyboard « Création de cours en ligne »

## Tableau récapitulatif

| N° | Titre | Moteur | Durée | Mots VO |
|---|---|---|---|---:|
| S01 | Générique d'ouverture | Remotion | 3,0 s | 4 |
| S02 | Problème : le PDF ne suffit pas | Remotion | 6,0 s | 11 |
| S03 | Promesse : l'ingénierie pédagogique | Remotion | 6,0 s | 11 |
| S04 | Annonce des cinq piliers | Remotion | 5,0 s | 9 |
| S05 | Définition du cours en ligne | Remotion | 6,0 s | 11 |
| S06 | Synchrone vs asynchrone | Remotion | 6,0 s | 11 |
| S07 | L'enseignant devient concepteur | Remotion | 6,0 s | 11 |
| S08 | Objectif opérationnel | Remotion | 6,0 s | 11 |
| S09 | Modèle ADDIE (5 phases) | Remotion | 6,0 s | 11 |
| S10 | Storyboard pédagogique | Remotion | 6,0 s | 11 |
| S11 | Scénario et supports texte-image-vidéo | Remotion | 6,0 s | 11 |
| S12 | Accessibilité WCAG 2.1 | Remotion | 6,0 s | 11 |
| S13 | Licences Creative Commons | Remotion | 6,0 s | 11 |
| S14 | Tutorat : forums, retour, suivi | Remotion | 6,0 s | 11 |
| S15 | Évaluation formative | Remotion | 5,0 s | 9 |
| S16 | Déploiement sur LMS | Remotion | 5,0 s | 9 |
| S17 | Synthèse : ingénierie et tutorat | Remotion | 5,0 s | 9 |
| S18 | Synthèse : objectifs, accès, droits | Remotion | 5,0 s | 9 |
| S19 | Boucle métriques et itération | Remotion | 5,0 s | 9 |
| S20 | Appel à l'action synthèse | Remotion | 5,0 s | 9 |
| S21 | Ressources en description | Remotion | 5,0 s | 9 |
| S22 | Écran de fin et abonnement | Remotion | 5,0 s | 9 |
| **Total** | — | — | **120,0 s** | **217 mots** |

## Respect des contraintes `brief.json` (brand-standard)

- **Durée totale** : 120,0 s — dans la fenêtre 100–125 s (target 120 s) ✅
- **Durées scènes** : toutes dans [2,5 ; 6] s (S01 intro 3,0 s ≤ genericMaxSeconds 3 s) ✅
- **Mots voix off** : 217 — dans le budget fr [175 ; 260] ✅
- **Séquençage temporel** : `start` de chaque scène = `end` de la précédente, sans trou ✅
- **IDs** : S01…S22 consécutifs sans saut ✅
- **Plans** : 1 (intro), 2 (hook ×3), 3 (concept ×5), 4 (process ×7), 5 (summary ×4), 6 (outro ×2) — numéros non décroissants, fenêtres respectées ✅
- **Langue** : `voiceoverLanguage: fr`, texte uniquement dans `voiceover.fr` / `onScreenText.fr`, direction LTR ✅
- **F09** (confiance faible) : jamais en chiffres, ni à l'écran, ni à la voix — formule qualitative uniquement ✅
- **Moteurs** : 22 scènes Remotion, 0 Blender, 0 Manim — pas de mélange de moteurs dans une scène ✅
- **Charte** : Navy `#0D1B2A` + orange `#FF6B2B`, pas de violet, pas de halo/dégradé, ease-out-expo, stagger 6, zoom ≤ 110 % ✅

## Répartition des moteurs

| Moteur | Scènes | Durée |
|---|---|---|
| Remotion | 22 / 22 | 120,0 s |
| Manim | 0 | — |
| Blender | 0 | — |

## Résultat de la validation obligatoire

```
PASS  output\creation-cours-en-ligne\storyboard.json
------------------------------------------------------------
Résumé : 1 fichier, 0 échec, 0 avertissement
```
Code de sortie : 0 (PASS) — `python scripts/validate.py output/creation-cours-en-ligne/storyboard.json` ✅

## Fichiers produits dans `output/creation-cours-en-ligne/`

1. `storyboard.json` — conforme au schéma `$schema`, validé (PASS, 0 erreur, 0 avertissement)
2. `storyboard.preview.md` — tableau récapitulatif + fiche détaillée par scène (visuel, voix off, texte écran)
3. `voiceover.md` — script complet avec timecodes début/fin, mots par scène, indications de jeu (ton, [pause courte])
4. `brief.json` — régénéré (étape 2½), `stale: false`, intègre les 22 scènes

## Décisions à soumettre au client

1. **Badge « Programme officiel tunisien » (S02)** : le public visé est transdisciplinaire (toutes disciplines), pas seulement SVT scolaire. Ce badge institutionnel est-il pertinent pour ce large public, ou doit-il être remplacé par un badge générique EDUAI ?
2. **Fait F09** (1 h de cours ≈ 10–50 h de production, confiance faible) : respect de l'instruction client — jamais affiché en chiffres, ni à l'écran, ni dans la voix. Aucune scène ne s'appuie dessus.
