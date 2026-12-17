# Visual Continuity Bible — la-structure-du-sol

> Produit par : Visual Continuity Director (Étape 11 du workflow 14 étapes)
> Date : 16/12/2026
> Slug : la-structure-du-sol
> Langue : ar

## 1. Palette de couleurs (charte 2026)

| Rôle | Code | Utilisation |
|------|------|-------------|
| Fond de scène | #0D1B2A (Navy 100) | Toutes les scènes |
| Panneaux | #1A2E4A (Navy 85) | Cartes, bandeaux |
| Accent principal | #FF6B2B (Orange 100) | Nœuds, badges, CTA — un seul par écran |
| Accent secondaire | #FF8C42 (Orange 80) | Surfaces actives |
| Chiffres clés | #FFB347 (Orange 60) | Sur navy (9,8:1) |
| Texte principal | #FFFFFF (Blanc) | Titres, étiquettes |
| Texte secondaire | #FFF8F0 (Crème) | Sous-titres, légendes |

**Interdits** : violet v2.7, vert, rose, cyan, ambre, corail, saumon, brun.

## 2. Conventions graphiques

| Élément | Convention | Règle |
|---------|------------|-------|
| Nœud | Orange 100, Ø 8-18 px | Un nœud = une idée |
| Flèche de flux | Orange 100, trait 3 px, courbe | Tracée ease-out-expo à la voix |
| Leader line | Blanc 30 %, coude 90° max, ancre Orange 100 Ø 6 px | Étiquettes de schémas |
| Pastille CTA | Orange 100, texte Navy 100 | CTA unique au plan 6 |
| Badge programme | Navy 85, filet Orange 30 | Programme officiel tunisien |
| Pastille composante | Orange 100 sur élément testé | Une par scène de test |

## 3. Représentations biologiques standardisées

| Élément | Représentation | Couleurs | Scènes d'apparition |
|---------|---------------|----------|---------------------|
| Sable | Particules minérales, rayures blanches | Blanc sur plaque grise | S04 |
| Argile | Pâte plastique malléable | Gris-beige | S05 |
| Humus | Matière organique, fumée noire | Noir (fumée) + Orange 100 (pastille) | S06 |
| Eau | Gouttes, vapeur | Bleu-blanc (représenté par blanc/crème sur navy) | S07 |
| Sels minéraux | Bulles d'effervescence | Blanc crème sur navy | S08 |
| Air | Bulles dans le sol | Blanc sur navy | S09 |
| Sol sableux | Particules grosses, eau passe vite | Beige clair | S10 |
| Sol argileux | Particules fines, eau retenue | Gris foncé | S11 |

## 4. Règles de mouvement

| Paramètre | Valeur | Source |
|-----------|--------|--------|
| Easing | ease-out-expo cubic-bezier(0.19, 1, 0.22, 1) | config/eduai.theme.json |
| Stagger | 6 images | config/video.properties.json |
| Zoom max | ≤ 110 % | config/video.properties.json |
| Cadence de coupe | 3-5 s | config/video.properties.json |
| Générique | ≤ 90 images (3 s) | config/video.properties.json |

**Interdits** : rebond, élasticité, pulsation, halo, dégradé décoratif, verre dépoli, vignette.

## 5. Éléments récurrents par scène

| Scène | Élément récurrent | Forme dans cette scène | Provenance (première scène) |
|-------|------------------|----------------------|----------------------------|
| S01 | Fond navy | Plein écran | — |
| S02 | Badge programme | En-tête colonne | S01 (fond navy) |
| S03 | Échantillon sol | Plein écran avec loupe | S02 (question) |
| S04 | Plaque de test | En bas de l'écran | S03 (échantillon) |
| S05 | Goutte d'eau | Sur l'argile | S04 (plaque) |
| S06 | Tube à essai | Vertical centre | S05 (goutte) |
| S07 | Tube à essai | Vertical centre (même que S06) | S06 |
| S08 | Tube à essai | Vertical centre (même que S06) | S07 |
| S09 | Échantillon sol | Compressé | S08 (tube) |
| S10 | Deux entonnoirs | Côté à côté | S09 (sol en ciment) |
| S11 | Deux entonnoirs | Côté à côté (même que S10) | S10 |
| S12 | Carte récapitulatif | Plein écran navy | S11 (entonnoirs) |
| S13 | Fond navy + CTA | Plein écran | S12 (carte) |

## 6. Transitions graphiques entre scènes consécutives

| De | Vers | Élément de liaison visuel | Type de transition |
|----|------|-------------------------|-------------------|
| S01 | S02 | Fond navy conservé | fade |
| S02 | S03 | Objet sol conservé | slide |
| S03 | S04 | Échantillon sol | cut |
| S04 | S05 | Plaque de test | cut |
| S05 | S06 | Échantillon sol | cut |
| S06 | S07 | Tube à essai conservé | cut |
| S07 | S08 | Tube à essai conservé | cut |
| S08 | S09 | Tube à essai | cut |
| S09 | S10 | Sol en entonnoir | zoom |
| S10 | S11 | Même dispositif | cut |
| S11 | S12 | Schéma récapitulatif | fade |
| S12 | S13 | Fond navy conservé | fade |

## 7. Décisions du Visual Continuity Director

- Charte appliquée : 2026 (navy + orange + crème)
- Éléments récurrents : 13 éléments identifiés
- Changements de style : aucun changement injustifié — tous les tests utilisent le même tube à essai
- Points nécessitant validation utilisateur : confirmation des couleurs pour l'eau (blanc/crème sur navy)

---
*Généré par : Visual Continuity Director — EDUAI Motion Studio v3.9*
*Statut : validé*
