# Guide d'identité visuelle — EDUAI Learning (charte graphique 2026, v3.8)

Ce fichier est la référence humaine de l'identité. La version machine lue par
les moteurs est `config/eduai.theme.json` — en cas de modification, changer les
deux ensemble. Référence absolue : **Charte graphique EDUAI Learning —
Édition 2026 · v1.0** (`EDUAI_Charte_Graphique.pdf`). Le **langage visuel du
storyboard** (v3.5, adopté des affiches de référence de la chaîne) est défini
dans `config/storyboard.design.json` et résumé au §6ter ci-dessous.

> **Origine** : identité issue du logo officiel de la chaîne — navy profond,
> gamme orange et crème, toque (mortier), tracé circuit et nœud orange.
> L'ancien thème violet « الأرجوان الأكاديمي » (`#A63CF2`, v2.7) est retiré.
> La **v3.2** retire aussi les dernières couleurs du premier thème (vert,
> ambre, rose, corail, saumon, bleus, brun `#CC4D12`) : plus une seule teinte
> hors charte dans tout le studio — schémas compris.

> **Profil alternatif « Science Lab »** (déc. 2026) : seconde identité
> visuelle pour les sujets labo/chimie/bio — paillasse claire `#EDF4F1`,
> ink `#14303A`, magenta de changement `#E0337B`, Lexend + Atkinson
> Hyperlegible. Thème machine `config/eduai.theme.science-lab.json`,
> composants de la catégorie `scienceLab`, guide complet
> `docs/SCIENCE-LAB.md`. La charte ci-dessous reste la marque par défaut ;
> le profil s'active scène par scène, jamais au milieu d'une leçon.

## 1) Personnalité de la marque

- **Sensation générale** : le navy structure et rassure, l'orange signale.
  Éditorial et scientifique — sérieux, jamais enfantin : le bachelier a
  besoin d'assurance. Le savoir commence tôt : le générique reste < 3 s.
- **Valeurs** : pédagogie d'abord · précision scientifique · innovation IA
  (assumée et visible — le motif circuit le raconte) · accessibilité.
- **Ton rédactionnel** : clair et engageant, rigoureux et précis,
  encourageant. Phrases courtes, une question d'accroche pour lancer chaque
  épisode ; le vocabulaire scientifique est défini dès sa première apparition.
- **Promesse** : « rendre les SVT limpides, de la 7ème année au Baccalauréat ».
- **Signature visuelle** : le nœud orange = le déclic (l'instant où la
  compréhension s'allume). Un nœud = une idée.

## 2) Les couleurs et quand les utiliser

| Couleur | Code | Usage | Ne pas utiliser pour |
|---|---|---|---|
| Navy 100 % | `#0D1B2A` | fond de toutes les scènes, génériques | — |
| Navy 85 % | `#1A2E4A` | panneaux, cartes, bandeaux sur navy | — |
| Navy 65 % | `#2C4A6E` | sous-titres/liens, texte secondaire sur clair | grandes surfaces |
| Orange 100 % | `#FF6B2B` | accent n°1 : nœuds, badges de chapitre, CTA, flèches clés | texte sur fond clair (2,7:1) |
| Orange 80 % | `#FF8C42` | surfaces actives, second accent, danger modéré | grandes surfaces |
| Orange 60 % | `#FFB347` | chiffres et surtitres sur navy (9,8:1), alertes douces | fonds clairs |
| Orange 30 % | `#FFCF8D` | filets doux, icônes, bordures chaudes | texte |
| Orange 10 % | `#FFF0E6` | fonds d'encadrés pédagogiques (sur clair) | — |
| Crème | `#FFF8F0` | texte secondaire sur navy, corps des organes dans les schémas | — |
| Gris clair | `#C4B5A5` | décor, filets, cellules du soi dans les schémas (≥18 px, contraste ≥4,5:1) | petits textes |
| Gris | `#8A7A6E` | métadonnées (≥18 px) | petits textes |
| Blanc | `#FFFFFF` | texte principal, hubs nerveux dans les schémas | — |

### Codage scientifique et états — v3.2 (tout dans la charte)

Le premier thème imposait des teintes hors charte pour le codage (vert
« biologie », rose « hormonal », cyan « génétique », ambre, corail). Depuis
la **v3.2**, chaque rôle reçoit un ton de la charte — jamais une teinte
étrangère :

| Rôle | Code charte (v3.2) | Remplace (1er thème — interdit) |
|---|---|---|
| Succès, confirmation | `#FF6B2B` Orange 100 | vert `#3DDC97` |
| Alerte douce, géologie | `#FFB347` Orange 60 | ambre `#FFB703` |
| Information, hormones | `#FFCF8D` Orange 30 | rose `#FF6EC7` |
| Danger modéré, génétique | `#FF8C42` Orange 80 | corail `#FF5C7A`, cyan `#22D3EE` |
| Anatomie / corps des organes | `#FFF8F0` Crème | saumon `#FF9E6B` |
| Cellules du soi (immunité) | `#C4B5A5` Gris clair | bleu glacier `#6BC7FF` |
| L'alerte, le signal (pathogène, perturbation, pic, sujet atteint) | `#FF6B2B` Orange 100 | corail `#FF5C7A` |
| Hub nerveux / bulbe | `#FFFFFF` Blanc | pervenche `#8FA8FF` |
| Voie motrice, muscle | `#FFF0E6` Orange 10 | corail musculaire `#FF7B5C` |
| Profondeur chaude (intro 3D, liseré discret) | `#FF8C42` Orange 80 | brun `#CC4D12` |

Règle de répartition : **62 % navy / 20 % crème / 8 % blanc / 10 % gamme
orange**. Un seul accent orange fort par écran — il appelle l'action
(abonnement, chapitre, exercice) ou porte l'essentiel (nœud, chiffre clé).

Combinaisons approuvées (charte) : Navy + Crème (16,5:1 AAA) · Navy + Blanc
(17,4:1 AAA) · Navy + Orange 100 (6,1:1 AA) · Navy + Orange 60 (9,8:1 AAA) ·
Orange 10 + Navy (15,6:1 AAA).

**Interdits** : texte orange sur crème (2,7:1) · crème sur gris clair (1,9:1) ·
dégradé chaud-froid en dehors du « AI » du logotype · **toute couleur hors
charte** (violet v2.7 et résidus du premier thème — cf. codage v3.2).

## 3) Typographie (la direction suit la langue du cours)

- Titres : **Cormorant Garamond** 300/400/500/600/700 (latin) — héros `96px`, titre de
  scène `72px`. Pour l'arabe : **Cairo** 700/800 (repli automatique).
- Corps et étiquettes : **DM Sans** 300/400/500/600/700 (latin) — étiquette `38px`,
  légende `30px`. Pour l'arabe : **Tajawal**.
- La pile `theme.ts` enchaîne Cormorant Garamond → Cairo et DM Sans → Tajawal : le
  navigateur choisit par glyphe, une seule identité pour ar/fr/en.
- **Signature typographique** : dans toute composition brandée, le segment
  « AI » se compose en Cormorant Garamond Italic, couleur Orange 100 — jamais
  en DM Sans (écho direct au logotype).
- Ne jamais descendre sous `26px` pour un texte lu (le mobile perd le plus
  petit). Une seule idée par ligne ; 12 mots maximum par élément textuel ;
  titre de miniature ≤ 5 mots.

## 4) Éléments graphiques — le motif circuit

- **Le nœud** : point de connexion orange, Ø 8–18 px. Un nœud = une idée ;
  sans information à porter, pas de nœud.
- **La ligne** : trait de 2 px, Navy 65 sur fonds clairs, blanc à 30 % sur
  fonds sombres. Angles à 90° uniquement, jamais de diagonale libre.
- **La trame** : trois niveaux de fond — Orange 10 %, Crème moyen `#F5EDE4`,
  blanc — pour hiérarchiser sans multiplier les cadres.
- Le motif reste un arrière-plan discret : **≤ 15 % de la surface visible**,
  et accompagne le sens de lecture (haut-gauche → droite en LTR).

## 5) Style visuel

- **Panneaux navy** : cartes Navy 85 % `#1A2E4A` **opaques**, bordure
  Navy 65 % — aucune transparence, aucun verre dépoli (le token
  `colors.glass` translucide est retiré en v3.8).
- **Grille de laboratoire** discrète en fond (lignes blanches à 5 %) —
  c'est la seule texture d'ambiance autorisée avec la trame hexagonale
  d'ouverture.
- Coins peu arrondis (6/10/16 px), pastilles `999px`.
- Icônes : linéaires (trait 2) à la couleur de l'élément, jamais remplies.
- **Fond Navy 100 à plat** : aucun dégradé de fond, aucune vignette,
  aucun halo — la profondeur vient de la hiérarchie des surfaces
  (Navy 100 → 85 → 65) et des filets.

## 5bis) Règle anti-AI-slop (v3.8)

L'objectif : des vidéos qui ressemblent à une **production éditoriale
humaine**, pas à un rendu d'IA générique. Les marqueurs ci-dessous sont
**interdits dans toute production** — ils sont le vocabulaire visuel du
« slop » généré :

| Marqueur interdit | Règle de remplacement |
|---|---|
| Halo / lueur / glow (`box-shadow: 0 0 Xpx`, `text-shadow`) | Rien — l'accent se porte par la couleur pleine Orange 100 |
| Dégradés décoratifs (texte, boutons, barres, fonds) | Aplats : Navy 100 à plat, texte blanc/crème plein, barres Orange 100 pleine |
| Verre dépoli / transparence de panneau | Panneau Navy 85 opaque à filet Navy 65 |
| Vignette / assombrissement des bords | Fond à plat, cadrage net |
| Pulsations, battements, boucles d'attention | Un élément se pose une fois (ease-out-expo) puis reste stable |
| Poussière / particules flottantes, bokeh | Aucune particule décorative — le décor porte du sens ou n'existe pas |
| Bloom / glare / néon | Aucun post-traitement lumineux — éclairage trois points sobre en 3D |
| Icône « sparkles » / emoji décoratif | Icônes linéaires du catalogue, une icône = une information |
| Tout-jailli-du-centre, compositions symétriques parfaites | Trois zones, un point focal unique (§6ter) |

En cas de doute, **la version la plus sobre reste la bonne** (§8.7).
La garde automatisée `scripts/brand_check.py` vérifie ces interdits à
chaque génération.

## 6) Personnalité du mouvement (charte 2026 · storyboard type v3.1.0)

- **Une seule courbe** : ease-out-expo `cubic-bezier(0.19, 1, 0.22, 1)` —
  très rapide au départ, posée à l'arrivée. **Aucun rebond, aucune
  élasticité.** (L'ancienne valeur `(0.22, 1, 0.36, 1)` était en réalité
  easeOutQuint — corrigée en v3.1.0.)
- Durées de référence : fondu croisé **250 ms** (8 img) · surtitre
  (lower third) **300 ms** (9 img) · balayage Orange 60 de chapitre
  **400 ms** (12 img) · phases du générique **800 ms** (24 img).
- Enchaînement : stagger **6 images** entre éléments successifs — jamais en
  bloc.
- **Générique < 3 s** (≤ 90 images à 30 fps) : nœuds allumés un à un
  (0–0,8 s) → circuit tracé (0,8–1,6 s) → mortier composé (1,6–2,4 s) →
  logotype posé, nœud final stable (2,4–3,0 s). Le contenu commence
  toujours tôt. Aucune pulsation après la pose (v3.8).
- **Rythme** : coupe toutes les **3 à 5 s** au rythme de la voix, zooms
  **≤ 110 %** sur les schémas, incrustations pédagogiques en Orange 10 %.
  Jamais de flash ni de secousse.
- Ces règles sont lisibles par les moteurs : `config/eduai.theme.json` →
  `motion` et `config/video.properties.json` → `motion` ; garde automatisée
  dans `scripts/brand_check.py` (la désynchronisation d'un seul fichier
  échoue).
- Surtitres : bandeau Navy 85 %, texte blanc DM Sans Medium `20px` (réf.),
  filet Orange 100 de `3px`, entrée glissement latéral, sortie en fondu.

## 6bis) Le storyboard type — 6 plans ≈ 2:00 (format `brand-standard`)

Le format standard de la chaîne pour tout nouveau cours, défini en machine
dans `config/video.properties.json: storyboardFormats.brand-standard`. Chaque
plan s'annonce « **01 —** », « **02 —** » … (numéro typographique DM Sans 800,
jamais en pastille — langage des affiches de référence) :

| N° | Plan | Fenêtre | Durée |
|---|---|---|---|
| 01 — | Générique d'ouverture | 0 → 3 s | ≤ 3 s (≤ 90 img) |
| 02 — | Accroche & Problématique | 3 → 20 s | 12-17 s |
| 03 — | Chapitre 1 : contexte & vocabulaire | 20 → 50 s | 25-30 s |
| 04 — | Chapitre 2 : mécanisme / démonstration | 50 → 1 min 30 | 35-40 s |
| 05 — | Synthèse : ce qu'il faut retenir | 1 min 30 → 1 min 50 | 15-20 s |
| 06 — | Conclusion & CTA | 1 min 50 → 2 min | 8-10 s |

- Chaque plan se découpe en scènes internes sur l'axe du rythme (coupes
  3-5 s) ; les scènes portent un champ `plan` croissant (1→6) validé par
  `scripts/validate.py`.
- Plan 6 : CTA Orange 100 à **texte Navy 100** — jamais l'inverse.
- Le format long `lesson-full` (6-8 min) reste disponible sur demande
  explicite pour les chapitres complets.

## 6ter) Le langage visuel du storyboard — design v2 (affiches de référence)

Adopté en **v3.5** des deux affiches de référence de la chaîne (l'affiche SVT
« Programme Officiel Tunisien » et le storyboard de parcours utilisateur en
6 étapes). Règle d'or : **la structure des affiches, les couleurs de la
charte.** Aucune teinte des affiches (teal, vert, or, rouge, sauge) n'entre
dans le studio — chacune est traduite en jeton charte (table dans
`config/storyboard.design.json: colorAdaptation`). Seul le fanion tunisien
reste autorisé comme **emblème officiel** (asset PNG, ≤ 2 % de l'écran,
uniquement dans le badge programme et le bandeau d'en-tête des documents).

### Bibliothèque de motifs (18 — jetons charte uniquement)

| Motif | Rôle | Plans |
|---|---|---|
| `circuit` | identité primaire : nœud = le déclic | 01, transitions |
| `hexLattice` | trame hexagonale moléculaire ≤ 15 %, s'estompe | 01 |
| `dnaHelix` | double hélice crème→orange à nœuds lumineux | 01/03/04 (génétique) |
| `isometricCutaway` | coupe géologique en strates orange/crème | 03/04 (géologie) |
| `vignetteInset` | médaillon d'écosystème tunisien (oasis) | 03 |
| `microscope` | microscope + loupe d'observation | 03/04 |
| `characters` | enseignante voilée orange + élève — vecteur plat | 02, 06 |
| `mascot` | robot tuteur blanc à antenne orange | 02, 05, exercices |
| `tabletDashboard` | tablette de bord notée (16/20) | 06 |
| `quizChips` | puces A/B/C/D (sélection = orange plein) | exercice accompagnant |
| `scoreCard` | carte résultats : trophée O60 + score + reco | 05 (gabarit récap) |
| `chatBubbles` | bulles élève / tuteur IA | 02, 06 |
| `leaderLine` | étiquettes à filet, ancre Ø 6 px O100 | 03/04 (schémas) |
| `flowArrow` | flèches courbes O100 tracées à la voix | 04 |
| `badgePanel` | badge « Programme Officiel » + fanion | 02 |
| `chipRow` | ≤ 4 puces Navy 85, icônes O60 | 02, 06 |
| `ctaPill` | pastille CTA pleine O100 à texte navy — unique | 06 |
| `footerBand` | bandeau calligraphié علوم الحياة والأرض + URL | 06 |

### Règles du design v2

1. **Trois zones par écran** (cluster → colonne centrale → cluster, ordre
   miroir en RTL) ; un point focal unique — nœud, chiffre ou question.
2. **Personnages et mascotte** n'apparaissent qu'aux plans 02 et 06 (+
   exercices) : la science occupe les plans 03-05.
3. **Un seul accent Orange 100 fort par écran** : si le plan prévoit nœud +
   flèche + CTA, seul le point focal reste O100, le reste passe O60/O30.
4. **Vecteur plat sans ombre portée ni halo** (v3.8) ; la profondeur
   vient de la hiérarchie des surfaces navy et des filets — jamais d'un
   effet.
5. **Panneaux arrondis** (rayon 10-16 px) : Navy 85 sur fond vidéo,
   alternance Crème ↔ Orange 10 sur documents clairs ; traits fins Navy 65.
6. **Documents storyboard** (préviews, références) : bandeau d'en-tête navy
   (logo + titre + fanion), grille 2×3 numérotée 01—06, flèches navy dans les
   gouttières, bandeau de pied (EDUAI Learning · charte 2026 ·
   www.eduai.learning · Tunisie).
7. **Maquettes UI** (quiz, résultats, tableau de bord, abonnement) : blanches
   à texte navy, accents orange — dans la vidéo elles n'apparaissent qu'aux
   plans 05-06 ; le quiz complet vit dans l'exercice accompagnant.

## 7) Composition de l'écran (la direction suit la langue du cours)

```
┌──────────────────────────────────────────────┐
│ [badge chapitre orange]          [logo mini]  │  ← barre haute discrète
│                                              │
│            zone de contenu principale        │  ← 70 % de l'écran
│      (schéma + étiquettes + flèches animées) │
│                                              │
│ [bandeau d'identification bas]               │  ← seulement si utile
│ ██████████████░░░░░░░░░░░░░░░░░░  04:12      │  ← progression Orange 100 à plat
└──────────────────────────────────────────────┘
```

## 8) Règles inviolables

1. Tout texte ≥ 4,5:1 de contraste ; blanc sur Navy 100 = 17,4:1 (AAA).
2. Jamais de texte orange sur fond clair ; le Gris clair ne porte jamais de
   texte.
3. Pas plus de deux couleurs d'accent dans une même carte ; un seul accent
   orange fort par écran.
4. Pas de scène sans un point focal unique et évident (où doit aller l'œil ?).
5. Le fond ne change pas radicalement entre deux scènes consécutives d'un
   même chapitre.
6. Le dégradé chaud-froid appartient au seul « AI » du logotype.
7. Le violet `#A63CF2` (identité v2.7) et **toutes** les couleurs du premier
   thème (`#3DDC97`, `#FFB703`, `#FF6EC7`, `#22D3EE`, `#53D8FB`,
   `#FF5C7A`, `#FF9E6B`, `#6BC7FF`, `#8FA8FF`, `#FF7B5C`, `#CC4D12`,
   `#0B1626`) sont interdits dans toute production — la charte n'offre que
   navy, gamme orange, crème et neutres. En cas de doute, la version la plus
   sobre reste la bonne. Utiliser le codage v3.2 du §2.
8. En arabe : le terme français entre parenthèses à sa première occurrence
   (« البربخ (Épididyme) ») ; jamais de texte arabe aligné à gauche.

## 9) Le logo

Tous les fichiers de `assets/brand/` proviennent **exclusivement des PNG
officiels de la chaîne** (v3.0.1) — aucun logo n'est dessiné, reconstruit ou
recoloré par script. L'ancien générateur vectoriel (`eduai_brand_logos.py`)
est supprimé : ses reconstructions géométriques dégradaient la marque.

| Fichier | Rôle | Source officielle |
|---|---|---|
| `logo-full.png` | logo officiel navy + orange (1245×854) — couvertures, supports clairs | `eduai_logo_t.png` |
| `logo-white.png` | variante blanche + orange (921×716) — **tous les fonds navy de la vidéo** : EndCard, en-têtes, miniatures, intro 3D | `eduai_logo_white_transparent2.png` |
| `logo-black.png` | copie officielle de `logo-full.png` — fonds clairs | `eduai_logo_t.png` |
| `logo-mark.png` | icône officielle (casquette-circuit, 851×933) — avatar, favicon, filigrane carré | `eduai_icon_transparent.png` |
| `logo-watermark.png` | variante blanche h. 160 px — incrustation vidéo | dérivée de `logo-white.png` |

- Zone de protection : marge X = moitié de la hauteur du mortier ; aucune
  typographie, image ou filet ne la pénètre.
- Tailles minimales : 120 px de large (écran) · 25 mm (impression) · en
  dessous, utiliser l'icône seule (32 px).
- Dans la vidéo : logo mini à 60 % d'opacité, ≤ 6 % de la hauteur de
  l'écran (`logo-watermark.png`, coin supérieur opposé à la pastille de
  chapitre) ; logo blanc en haut de miniature (côté début de lecture).
- Fond navy dans la vidéo → toujours `logo-white.png` (jamais la version
  navy : contraste insuffisant sur `#0D1B2A`).
- En conclusion : logo blanc complet posé à plat sur navy + bouton
  d'abonnement Orange 100 plein à texte navy — sans halo ni ombre.
- Ne jamais : déformer, incliner, recolorer, redessiner, ajouter une ombre
  portée ou dissocier les éléments du logotype.
- Remplacement par un nouveau logo officiel : `eduai_brand_assets.py key
  <nouveau.png> --slot full|white|mark` puis `variants` (cf.
  `assets/brand/README.md`).
- Le logo officiel reste la propriété de la chaîne EDUAI Learning — usage
  interne au studio uniquement.
