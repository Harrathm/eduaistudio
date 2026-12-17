# Narrative Architecture — pilote-evolution

**Livrable du Narrative Architect** — Étape 6 du pipeline v3.9  
**Généré le** : 2026-12-17T18:10:00  
**Leçon** : SVT4SE-EVOL-ARBRE — L'arbre phylogénétique et les preuves de l'évolution  
**Format** : brand-standard ≈ 2:00

---

## 1. Fil conducteur

De l'observation des similitudes entre vertébrés à la construction de l'arbre phylogénétique, quatre preuves convergentes mènent à une conclusion unique : l'ascendance commune.

---

## 2. Message essentiel

Les espèces actuelles partagent un ancêtre commun, démontré par l'anatomie comparée, l'embryologie, la biologie moléculaire et la phylogénétique.

---

## 3. Séquences scène par scène

| Scène | Rôle | Pourquoi maintenant ? | Lien au précédent | Prépare le suivant | Concepts | Faits | Misconceptions | Refs visuels |
|-------|------|----------------------|-------------------|-------------------|----------|-------|----------------|--------------|
| S01 | accroche | Ouvrir la problématique de l'ascendance commune | aucun (première scène) | Présenter la première preuve anatomique | [] | [] | [] | [] |
| S02 | première preuve | Passer de la problématique à la preuve concrète | Répondre à S01 en montrant l'homologie anatomique | Passer à l'homologie embryonnaire | [C01-anatomie-comparee] | [F01] | [] | [V01-couleurs-os] |
| S03 | deuxième preuve | Passer de l'homologie macroscopique à l'embryonnaire | S02 a établi l'homologie visible | Passer à l'homologie moléculaire invisible | [C02-embryologie] | [F02] | [] | [V02-stades-embryonnaires] |
| S04 | troisième preuve | Passer de l'homologie visible à l'invisible | S03 a établi l'homologie embryonnaire | Fournir les données pour l'arbre | [C03-biologie-moleculaire] | [F03] | [] | [V03-chaines-acides-amines] |
| S05 | synthèse structurante | Construire l'arbre à partir des preuves accumulées | S04 a fourni les données moléculaires | Fournir l'arbre complet pour S06 | [C04-arbre-phylogenetique] | [F04] | [] | [V04-arbre-phylogenetique] |
| S06 | résolution / conclusion | Répondre à la problématique de S01 | S05 a construit l'arbre | aucun (dernière scène) | [C05-synthesis-evolutive] | [F05] | [L'homme descend du singe actuel., L'évolution a un but vers le « plus parfait ».] | [V04-arbre-phylogenetique] |

Pour chaque scène, les trois questions narratives doivent être répondues :
1. **Pourquoi maintenant ?** — justification de l'apparition à ce point de la vidéo
2. **Lien au précédent** — concepts, visuels ou question ouverte hérités de la scène précédente
3. **Prépare le suivant** — informations transmises à la scène suivante

---

## 4. Contrats de transition

| From | To | In | Out | Justification In | Justification Out | Visual Continuity In | Visual Continuity Out |
|------|----|----|-----|------------------|-------------------|----------------------|-----------------------|
| S01 | S02 | slide | slide | Glissement depuis l'accroche | Préparer la preuve anatomique | aucun (première scène) | couleur kaki conservée |
| S02 | S03 | slide | slide | Poursuite du glissement horizontal | Préparer l'embryologie | couleur kaki conservée | style de superposition |
| S03 | S04 | slide | slide | Poursuite du glissement horizontal | Préparer la biologie moléculaire | style de superposition | code couleur acides aminés |
| S04 | S05 | slide | slide | Poursuite du glissement horizontal | Préparer la synthèse phylogénétique | code couleur acides aminés | branches de l'arbre |
| S05 | S06 | fade | fade | Fondu depuis l'arbre construit | Clôture en douceur | arbre complet en fond | aucun |

Chaque transition in(Sn) doit être le miroir de transitionOut(Sn-1). Le fondu par défaut est interdit à partir de la 3e scène consécutive du même chapitre sans justification.

---

## 5. Notes narratives

Le fil conducteur progresse de la preuve macroscopique (anatomie) vers la preuve moléculaire (cytochrome c), puis vers la synthèse (arbre phylogénétique), créant une montée en puissance logique.

---

*Gabarit v3.9 — EDUAI Motion Studio.*
