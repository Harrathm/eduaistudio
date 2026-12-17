# Visual Continuity Bible — pilote-evolution

**Livrable du Visual Continuity Director** — Étape du pipeline v3.9  
**Généré le** : 2026-12-17T18:30:00  
**Leçon** : SVT4SE-EVOL-ARBRE — L'arbre phylogénétique et les preuves de l'évolution  
**Format** : brand-standard ≈ 2:00

---

## 1. Jeton de thème utilisés

| Jeton | Valeur | Origine |
|-------|--------|---------|
| domain.anatomy | #C4B5A5 | eduai.theme.json → colors.domain.anatomy |
| brand.primary | #FF6B2B | eduai.theme.json → colors.brand.primary |
| state.warning | #FFB347 | eduai.theme.json → colors.state.warning |
| text.primary | #FFFFFF | eduai.theme.json → colors.text.primary |

---

## 2. Éléments visuels récurrents

| ID | Concept | Type | Couleur (jeton) | Valeur | Forme / style | Position | Proportions | Mouvement | Scènes |
|----|---------|------|-----------------|--------|---------------|----------|-------------|-----------|--------|
| V01 | C01-anatomie-comparee | os-femoral-stylise | domain.anatomy | #C4B5A5 | icône os fémoral stylisé, trait 2px, remplissage plat gris-rosé | haut-gauche du panneau | 28x24px, 1.5% écran | apparition fondu ease-out-expo, stagger 6, pas de pulsation | S02, S03, S04, S06 |
| V02 | C02-embryologie | oeuf-stylise | brand.primary | #FF6B2B | icône œuf embryonnaire stylisé, contour 2px, remplissage plat orange | centre du panneau | 26x22px, 1.2% écran | apparition glissement vertical ease-out-expo, stagger 6, pas de pulsation | S03, S05 |
| V03 | C03-biologie-moleculaire | chaîne-adn-abstraite | state.warning | #FFB347 | chaîne 3 sphères reliées, trait 2px, remplissage plat orange-pâle | bas-droite du panneau | 40x16px, 2.5% écran | apparition séquentielle ease-out-expo, stagger 6, pas de pulsation | S04, S05 |
| V04 | C04-arbre-phylogenetique | flèche-phylogénétique | text.primary | #FFFFFF | flèche vectorielle, trait 3px, pointe losange arrondi | diagonale gauche-bas → droite-haut | 40% largeur écran, trait 3px | tracé progressif ease-out-expo, pas de pulsation | S05, S06 |

Détail par élément :

**V01** — C01-anatomie-comparee : icône vectorielle plate représentant un os fémoral stylisé, trait 2px, remplissage plat gris-rosé, sans halo, sans glow, sans dégradé. Couleur domain.anatomy (#C4B5A5). Position haut-gauche du panneau de scène, proportions hauteur 28px, largeur 24px, environ 1.5% de la surface écran. Mouvement apparition par fondu progressif ease-out-expo, stagger 6 images, aucun zoom, pas de pulsation, pas de boucle d'attention. Apparaît dans les scènes S02, S03, S04, S06. Contrainte : même couleur gris-rosé domain.anatomy et même forme d'os fémoral dans toutes les scènes où V01 apparaît.

**V02** — C02-embryologie : icône vectorielle plate représentant un œuf embryonnaire stylisé, contour 2px, remplissage plat orange, sans halo, sans glow. Couleur brand.primary (#FF6B2B). Position centre du panneau de scène, proportions hauteur 26px, largeur 22px, environ 1.2% de la surface écran. Mouvement apparition par glissement vertical ease-out-expo, stagger 6 images, aucun zoom, pas de pulsation. Apparaît dans les scènes S03, S05. Contrainte : même couleur orange brand.primary et même forme d'œuf embryonnaire dans toutes les scènes où V02 apparaît.

**V03** — C03-biologie-moleculaire : chaîne d'acides aminés abstraite, 3 sphères reliées par lignes, trait 2px, remplissage plat orange-pâle, sans dégradé. Couleur state.warning (#FFB347). Position bas-droite du panneau de scène, proportions largeur 40px, hauteur 16px, environ 2.5% de la surface écran. Mouvement apparition séquentielle par sphère ease-out-expo, stagger 6 images, aucun zoom, pas de pulsation. Apparaît dans les scènes S04, S05. Contrainte : même couleur orange-pâle state.warning et même forme de chaîne 3 sphères dans toutes les scènes où V03 apparaît.

**V04** — C04-arbre-phylogenetique : flèche vectorielle plate, trait 3px, pointe en losange arrondi, sans dégradé, sans ombre portée. Couleur text.primary (#FFFFFF). Position diagonale ascendante de gauche-bas vers droite-haut, proportions longueur 40% de la largeur écran, trait 3px, pointe 8px. Mouvement tracé progressif de la queue vers la tête ease-out-expo, pas de pulsation, pas de boucle d'attention. Apparaît dans les scènes S05, S06. Contrainte : même couleur blanc text.primary et même forme de flèche à pointe losange dans S05 et S06.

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

Bible visuelle du pilote « arbre phylogénétique ». Chaque élément Vxx utilise un jeton de couleur distinct du thème eduai.theme.json. Aucun motif interdit v3.8.

---

*Gabarit v3.9 — EDUAI Motion Studio.*
