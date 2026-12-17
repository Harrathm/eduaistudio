# Visual Continuity Bible — composantes-du-sol-7e-annee

> Produit par : Visual Continuity Director (Étape 11 du workflow 14 étapes)
> Date : 2026-12-17
> Slug : composantes-du-sol-7e-annee
> **Profil visuel : Science Lab (alternatif)** — la charte navy/orange reste la marque par défaut du studio ; ce profil a été choisi explicitement pour cette leçon laboratoire.

## 1. Palette de couleurs (Science Lab — `config/eduai.theme.science-lab.json`)

| Jeton | Hex | Rôle |
|-------|-----|------|
| background (paillasse) | `#EDF4F1` | Fond clair plat, jamais de dégradé |
| ink | `#14303A` | Contours, titres, humus |
| accent (magenta) | `#E0337B` | **Uniquement** l'élément qui change maintenant |
| glass | `#9CCFD3` | Verrerie + eau |
| support | `#5E7A82` | Unités, lignes secondaires |
| minéral (contenu) | `#8F5610` | Sable/argile — couleur de **contenu**, constante |

> ⚠️ Le template 07 mentionne la charte 2026 ; pour ce slug le profil Science Lab fait foi (décision utilisateur consignée au storyboard).

## 2. Conventions graphiques

- **Nœud d'ancrage + leader line** (`LeaderLabel`) : point → trait tracé en 9 images → texte en fondu 6 images.
- **Flèches de séquence** : vers la **gauche** (RTL arabe).
- **Pastille de chapitre** (`LabShell`) : filet encre, point magenta = chapitre actif.
- **Cartes** : blanches opaques, filet encre 1.5-3 px — aucun verre dépoli, aucune ombre (anti-slop v3.8).

## 3. Représentations standardisées par élément

| Élément | Représentation | Origine → Évolution |
|---------|----------------|---------------------|
| Sable | Cercles bruns gros rugueux | S03 (zone) → S04 (zoom) → S05 (détection) |
| Argile | Ellipses brunes fines | S03 → S04 → S05 → S13 (serrées) |
| Humus | Masse encre foncée | S03 → S06 (formation) → S07 (noircie) |
| Eau | Ellipses/verre #9CCFD3 | S03 → S08 → S09 (vapeur) |
| Air | Ellipses blanches | S03 → S10 → S11 (bulles) |
| Sels dissous | Petits points blancs dans l'eau | S08 → S09 (effervescence) |

## 4. Règles de mouvement

- Easing unique **ease-out-expo** ; stagger **6 images** ; zoom ≤ **110 %**.
- Lignes de rappel : tracé 9 images ; texte : fondu 6 images ; contours d'appareillage : 24 images.
- Aucune pulsation, aucun halo, aucun rebond — un élément se pose une fois et reste stable.
- Cadence de coupe 3-5 s au rythme de la voix ; l'équation arrive **après** l'effet vu.

## 5. Éléments récurrents par scène (provenance et évolution)

- `LabShell` (paillasse + filet de réflexion à 70,3 %) : S01→S18, continuité de fond.
- Grain brun minéral : S03→S04→S05→S12→S13 (même couleur de contenu).
- Label vert→magenta sur l'élément **en cours** uniquement (S03-S13).

## 6. Transitions graphiques entre scènes consécutives

`fade` 8 images partout, justifié narrativement dans storyboard.json ; l'élément conservé est nommé (`visual_continuity_in/out`) : couleur de contenu du composant traité.

## 7. Typographie (Science Lab adaptée au RTL)

- Display : Lexend 700 (repli Cairo pour l'arabe) — titres.
- Labels : Atkinson Hyperlegible 700 (repli Tajawal).
- Direction `rtl` forcée dans `LabShell dir="rtl"` : alignement à droite, flèches vers la gauche.
- ≤ 12 mots par élément de texte ; contraste ≥ 4.5:1 sur paillasse claire.

## 8. Décisions du Visual Continuity Director

- Couleurs de **contenu** (brun minéral, encre humus, verre eau) constantes d'une scène à l'autre ; seul le magenta signale le changement.
- Aucun actif 3D/MoleculeInset (hors sujet : pas de molécule dans ce chapitre).
- Badge `×1` « زمن حقيقي » en S11 : la simulation tourne en temps réel, honnêteté du style.

---
*Généré par : Visual Continuity Director — EDUAI Motion Studio v3.9*
*Statut : validé*
