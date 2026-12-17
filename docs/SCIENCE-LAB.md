# Profil Science Lab — seconde identité visuelle du studio

> Source : motionforge style « Science Lab » (`STYLE.md`, déc. 2026, MIT) —
> adapté aux moteurs EDUAI et soumis aux lois du studio (anti-slop v3.8 +
> ease-out-expo / stagger 6 / zoom ≤ 110 %).
> **La charte navy/orange (`config/eduai.theme.json`) reste la marque EDUAI
> par défaut** — ce profil s'active scène par scène, sans toucher aux leçons
> existantes.

## 1. Essence et usage

- **En une phrase** : voir l'expérience et les particules derrière au même moment.
- **Adjectifs** : clair, exact, manuel.
- **Signature** : le liquide d'un bécher change de couleur pendant que la
  molécule de l'inset casse et reforme ses liaisons.
- **Pour** : réactions chimiques, états de matière, biologie cellulaire,
  techniques de labo, démonstrations, un sujet de science expliqué.
- **À évier** : conseil médical, expériences dangereuses, sujets sans mise en
  place physique.
- **Honnêteté** : équilibrez les équations ; quantités citées ; pied
  « simulation » sur tout rendu simulé ; couleurs d'écran = vrai indicateur.

## 2. Palette (5 jetons canon + dérivés)

| Jeton | Hex | Rôle |
|---|---|---|
| background | `#EDF4F1` | paillasse claire |
| ink | `#14303A` | labels, équations, contours |
| accent | `#E0337B` | **le changement, rien d'autre** |
| glass | `#9CCFD3` | verrerie teintée + liquide par défaut |
| support | `#5E7A82` | unités, lignes de rappel, labels secondaires |

- Dérivés : `surface` (raised/band/sunken), `accentScale` (a100→a10),
  `glassScale`, `text`, `state` (dérivés ≥ 4,5:1), `highlight` (reflet verrerie).
- **CPK = contenu, pas palette** (`colors.cpk`) : carbone gris foncé,
  hydrogène blanc cerné, oxygène rouge, azote bleu — constant toute la vidéo.
- Règle d'or : **le magenta ne marque que la chose qui change maintenant**.

## 3. Typographie

| Rôle | Police | Poids / taille |
|---|---|---|
| Display | **Lexend** | 700, 96–120 px, sentence case, −0.02 em |
| Labels | **Atkinson Hyperlegible** | 700, 34 px (l/1/I et 0/O distincts) |
| Équations | Atkinson Hyperlegible | 400, 56 px (→ et ⇌ vérifiés) |
| Légendes | Lexend | 600, 50 px |
| Repli | Noto Sans | grec μ/Δ, cyrillique — latin + partout |

Fichiers : `assets/fonts/{Lexend,Atkinson_Hyperlegible,Noto_Sans}/` (OFL,
téléchargés) — chargés par `fonts.ts`, synchronisés vers `public/` par
`sync-assets.js`. Sous/indices à 70 % de taille, jamais simulés par espacement.
Direction : **LTR** (fr/en) — les leçons arabes restent sur la charte par défaut.

## 4. Mouvement (loi du studio + durées du style)

- **Inchangé** : ease-out-expo, stagger 6 images, zoom ≤ 110 %, cadence
  3–5 s, aucune pulsation, aucun halo.
- Durées signature (`motion.signatureFrames` du thème) :

| Geste | Style | Images @30fps |
|---|---|---|
| tracé ligne de rappel | 0.3 s | 9 |
| fondu texte label | 0.2 s | 6 |
| tracé contour appareil | 0.8 s | 24 |
| sortie label / glissement | 0.3 / 0.4 s | 9 / 12 |
| chute de goutte | 0.4 s | 12 |
| bascule de teinte | temps réel scaled | 30 (défaut) |
| rétrécissement liaisons / dérive atomes / poussée | 0.3 / 0.6 / 0.3 s | 9 / 18 / 9 |

- Caméra : poussée 2D 3 % sur la partie active ; orbite 3D ≤ 15° ;
  molécules 20–30 °/s sur y.
- Coupes franches entre étapes ; l'équation arrive **après** l'effet vu.

## 5. Composants (indexés dans `library.json` → catégorie `scienceLab`)

| Composant | Rôle |
|---|---|
| `LabShell` | conteneur de scène clair : paillasse + filet de réflexion + pastille chapitre + progression |
| `LeaderLabel` | label nu + ligne de rappel tracée (0,3 s), `active` = magenta |
| `MeasurementCallout` | crochet de mesure + valeur qui s'écrit (« 25.0 mL ») |
| `IndicatorVial` | bécher vecteur + ménisque + goutte + virage d'indicateur |
| `MoleculeInset` | inset circulaire ball-and-stick, rotation y (projection cos), CPK |
| `SpeedBadge` | pastille mono « ×8 » obligatoire sur tout footage accéléré |

Jetons : `SCIENCE_LAB`, `slColor()`, `slScale()`, `slState()`, `slAtom()` —
importés depuis `src/theme.ts` (aucune valeur brute dans les scènes).

## 6. Scènes signatures (recettes dans le thème)

1. **Appareillage étiqueté** — contour tracé 0,8 s, puis ≤ 5 labels en cascade.
2. **Échange de liaisons** — flèche tracée, bâtons rétrécis, atomes dérivent,
   nouvelles liaisons poussent.
3. **Virage de l'indicateur** — goutte, teinte → magenta sur le temps réel
   légendé.
4. **Appel de mesure** — crochet ménisque → graduation, valeur avec chiffres
   significatifs.
5. **Saut d'échelle** — bécher → cellule → molécule en 3 coupes (cm, µm, nm).

**Échec fréquent à éviter** : gétrie moléculaire fausse (vraies coordonnées),
encombrement de labels (> 5), couleurs de liquide qui ne suivent pas le vrai
réactif.

## 7. Traduction des templates motionforge → moteurs EDUAI

| Template hyperframes | Équivalent EDUAI |
|---|---|
| `kinetic-title` | `KineticTitle` |
| `checklist-reveal` | `StaggerReveal` + `LeaderLabel` |
| `stat-counter` | `CounterStat` |
| `word-captions` | `KineticText` |
| `product-turntable-3d` (three.js) | `MoleculeInset` (SVG, zéro dépendance) ou Blender U1 pour un GLB réel |
| `qa-review` | `/review` (scientific-reviewer) |

Le mix suit le profil d'éditeur du studio (`master.py`, −16 LUFS) — la valeur
−14 LUFS du style est une référence motionforge.

## 8. Démonstration

```
cd engines/remotion2d
npm run verify            # 8/8 règles (y compris index scienceLab)
npx remotion render src/index.tsx ScienceLabDemo out/science-lab-demo.mp4 --crf=18
```

10 s en 3 plans : appareillage étiqueté → virage de l'indicateur + mesure +
badge ×8 → inset molécule H₂O (CPK, angle réel 104,5°).

## 9. Fichiers du profil

```
config/eduai.theme.science-lab.json          thème machine-readable complet
engines/remotion2d/src/theme.ts               export SCIENCE_LAB + helpers sl*
engines/remotion2d/src/fonts.ts               Lexend / Atkinson Hyperlegible / Noto Sans
engines/remotion2d/src/components/{LabShell,LeaderLabel,MeasurementCallout,
  IndicatorVial,MoleculeInset,SpeedBadge}.tsx composants (catégorie scienceLab)
engines/remotion2d/src/compositions/ScienceLabDemo.tsx   démo 10 s
assets/fonts/{Lexend,Atkinson_Hyperlegible,Noto_Sans}/   polices OFL
```

## 10. Activation dans une leçon

1. Choisir le profil au storyboard (sujet labo/chimie/bio — décision humaine
   au moment de la validation du storyboard).
2. Dans le code scène : importer les jetons depuis `../theme`
   (`SCIENCE_LAB`, `slColor`, …) et les composants `scienceLab`.
3. `LabShell` remplace `SceneShell` pour le fond ; LTR forcé.
4. Porte qualité habituelle : `npm run verify` puis `/review` avant export.
