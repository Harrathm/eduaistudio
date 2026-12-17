# Visual Continuity Bible — pilote-evolution

**Livrable du Visual Continuity Director** — Étape du pipeline v3.9  
**Généré le** : 2026-12-17T18:30:00  
**Leçon** : SVT4SE-EVOL-ARBRE — L'arbre phylogénétique et les preuves de l'évolution  
**Format** : brand-standard ≈ 2:00

---

## 1. Jeton de thème utilisés

| Jeton | Valeur | Origine |
|-------|--------|---------|
| brand.primary | #FF6B2B | eduai.theme.json → colors.brand.primary |
| domain.biology | #FF6B2B | eduai.theme.json → colors.domain.biology |
| bg.surface | #1A2E4A | eduai.theme.json → colors.bg.surface |
| text.primary | #FFFFFF | eduai.theme.json → colors.text.primary |

---

## 2. Éléments visuels récurrents

| ID | Concept | Type | Couleur (jeton) | Valeur | Forme / style | Position | Proportions | Mouvement | Scènes |
|----|---------|------|-----------------|--------|---------------|----------|-------------|-----------|--------|
| V01 | C01-anatomie-comparee | icon | domain.biology | #FF6B2B | icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow | haut-gauche du panneau | 24x24 px, 3% largeur écran | apparition ease-out-expo, stagger 6, zoom ≤110%, pas de pulsation | S02, S03, S04, S06 |
| V02 | C02-embryologie | icon | brand.primary | #FF6B2B | icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow | centre du panneau | 24x24 px, 3% largeur écran | apparition ease-out-expo, stagger 6, zoom ≤110%, pas de pulsation | S03, S05 |
| V03 | C03-biologie-moleculaire | icon | brand.primary | #FF6B2B | icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow | bas-droite du panneau | 24x24 px, 3% largeur écran | apparition ease-out-expo, stagger 6, zoom ≤110%, pas de pulsation | S04, S05 |
| V04 | C04-arbre-phylogenetique | flowArrow | text.primary | #FFFFFF | flèche vecteur plat, trait 3px, pointe arrondie, pas de dégradé | diagonale ascendante gauche-bas vers droite-haut | longueur 40% largeur écran, trait 3px | tracé progressif ease-out-expo, pas de pulsation | S05, S06 |

Détail par élément :

**V01** — C01-anatomie-comparee : icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow. Couleur domain.biology (#FF6B2B). Position haut-gauche du panneau, proportions 24x24 px, 3% de la largeur écran. Mouvement apparition ease-out-expo, stagger 6 images, zoom ≤ 110 %, pas de pulsation. Apparaît dans les scènes S02, S03, S04, S06. Contrainte : même couleur orange biologie dans toutes les scènes.

**V02** — C02-embryologie : icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow. Couleur brand.primary (#FF6B2B). Position centre du panneau, proportions 24x24 px, 3% de la largeur écran. Mouvement apparition ease-out-expo, stagger 6 images, zoom ≤ 110 %, pas de pulsation. Apparaît dans les scènes S03, S05. Contrainte : même couleur brand.primary dans toutes les scènes.

**V03** — C03-biologie-moleculaire : icône vecteur plat 24x24, trait 2px, pas de halo, pas de glow. Couleur brand.primary (#FF6B2B). Position bas-droite du panneau, proportions 24x24 px, 3% de la largeur écran. Mouvement apparition ease-out-expo, stagger 6 images, zoom ≤ 110 %, pas de pulsation. Apparaît dans les scènes S04, S05. Contrainte : même couleur brand.primary dans toutes les scènes.

**V04** — C04-arbre-phylogenetique : flèche vecteur plat, trait 3px, pointe arrondie, pas de dégradé. Couleur text.primary (#FFFFFF). Position diagonale ascendante gauche-bas vers droite-haut, proportions longueur 40% de la largeur écran, trait 3px. Mouvement tracé progressif ease-out-expo, pas de pulsation. Apparaît dans les scènes S05, S06. Contrainte : même couleur blanc et même forme de flèche dans S05 et S06.

---

## 3. Motifs interdits (charte v3.8 anti-slop)

Les motifs suivants sont **jamais autorisés** dans cette bible :
- glow, pulsation, halo, dégradé décoratif, transparence de panneau, ombre lumineuse, vignette, vert hors palette.

---

## 4. Règles de continuité visuelle

- Chaque élément Vxx conserve la **même couleur (jeton)**, la **même forme** et les **mêmes proportions** dans toutes les scènes où il apparaît.
- Un élément Vxx ne peut être introduit que dans une scène et doit être réutilisé (pas redéfini) dans les scènes suivantes.
- La couleur doit toujours provenir d'un jeton de `eduai.theme.json` — jamais un hex libre.
- Un seul accent Orange 100 (#FF6B2B) fort par écran (règle `unSeulAccent`).
- Pas de glow, pas de pulsation, pas de boucle d'attention (règle `noPulse` / anti-slop v3.8).

---

## 5. Notes

Bible visuelle du pilote « arbre phylogénétique ». Tous les éléments utilisent des jetons de thème eduai.theme.json. Aucun motif interdit v3.8.

---

*Gabarit v3.9 — EDUAI Motion Studio.*
