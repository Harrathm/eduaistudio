# Migration charte graphique 2026 — EDUAI Motion Studio v2.9 → v3.0

Ce dossier (à la racine du studio) applique la **charte graphique EDUAI
Learning — Édition 2026** (navy `#0D1B2A` + gamme orange `#FF6B2B` + crème
`#FFF8F0` · Playfair Display & Inter · motif circuit) à la place de
l'identité violette v2.7 (`#A63CF2`). Tout se fait en 4 commandes.

## 1. Ce que contient ce kit (arborescence = arborescence du studio)

```
config/
  eduai.theme.json            ← thème machine v3.0 (source de vérité)
  brand.md                    ← guide humain réécrit (charte 2026)
  video.properties.json       ← typographie Playfair/Inter + replis arabes
  studio.properties.json      ← définition d'identité + entrée upgrades v3.0
engines/
  manim/eduai_style.py        ← THEME navy/orange + polices auto ar↔latin
  blender/eduai_materials.py  ← THEME sRGB charte 2026
  blender/templates/brand_intro.py ← générique 3 s (charte) + ratio logo auto
  mastering/subtitles.py      ← ASS : blanc / Navy 85 / secondaire orange
  social-export/thumbnails.py ← gabarit miniature charte (page 10)
  remotion2d/src/fonts.ts     ← chargement Playfair + Inter + Cairo + Tajawal
  remotion2d/src/theme.ts     ← piles de polices avec repli arabe
assets/
  backgrounds/*.svg           ← 4 fonds refaits (navy + orange + circuit)
  brand/*                     ← 7 fichiers logo (officiels charte 2026)
  fonts/PlayfairDisplay/*.ttf ← +OFL (400i, 700, 800)
  fonts/Inter/*.ttf           ← +OFL (400, 500, 600, 800)
  fonts/README.md             ← installation système (Manim/rsvg)
scripts/
  brand_check.py              ← contrôles v3.0 (50 vérifications)
  migrate_charte_v3.py        ← recoloration unique des 13 schémas SVT
  eduai_brand_logos.py        ← générateur SVG restylé charte 2026
  eduai_brand_assets.py       ← INK_DARK navy (variantes logo)
  eduai_v26_diagrams.py       ← palette des schémas v3.0
.opencode/
  agent/motion-designer.md    ← exemple de couleur interdite mis à jour
  agent/manim-animator.md     ← politique polices charte 2026
  command/doctor.md           ← vérification des 4 polices
README.md                     ← paragraphe identité v3.0
```

## 2. Migration (à la racine du studio)

```bash
# (0) sauvegarde recommandée : zip ou git commit de l'état actuel

# (1) copier le kit dans le studio (l'arborescence du kit = celle du studio)
#     Windows PowerShell : Copy-Item -Recurse -Force eduai-charte-kit\* .
#     Linux/macOS        : cp -r eduai-charte-kit/. .

# (2) recolorer les 13 schémas SVT existants (idempotent)
python scripts/migrate_charte_v3.py

# (3) resynchroniser les assets Remotion (polices + logos + fonds → public/)
cd engines/remotion2d && npm run assets:sync && cd ../..

# (4) vérifier
python scripts/brand_check.py --strict   # → PASS — 50 contrôles OK
cd engines/remotion2d && npm run verify && npm run typecheck && cd ../..
```

## 3. Après la migration

- Régénérer les miniatures des leçons existantes :
  `python engines/social-export/thumbnails.py output/<slug>`
  (les SVG/PNG de `examples/` et `output/` restent violets sinon — ce sont
  des artefacts, non scannés par brand_check).
- Génériques 3D : `brand_intro.py` rend désormais **90 frames (3 s)** —
  charte : « le générique reste sous 3 secondes ».
- Manim : installer les 4 polices sur le système (`assets/fonts/README.md`),
  sinon les textes latins tombent en carrés. Les scènes utilisent
  `heading_font(text)` / `body_font(text)` — détection automatique ar/lat.

## 4. Correspondance des couleurs (v2.7 → charte 2026)

| Rôle | Avant (v2.7) | Après (2026) |
|---|---|---|
| Fond profond | `#130226` | `#0D1B2A` Navy 100 % |
| Surface | `#1D0740` | `#1A2E4A` Navy 85 % |
| Raising | `#2A0C57` | `#2C4A6E` Navy 65 % |
| Accent principal | `#A63CF2` violet | `#FF6B2B` Orange 100 % |
| Accent profond | `#7A1AD6` | `#CC4D12` orange brûlé |
| Secondaire | `#CE6FF2` orchidée | `#FF8C42` Orange 80 % |
| Tertiaire / neutre chaud | `#E8E8F2` argent | `#FFCF8D` Orange 30 % |
| Texte principal | `#F5F2FB` | `#FFFFFF` (17,4:1 sur navy) |
| Texte secondaire | `#D9D2E9` | `#FFF8F0` crème |
| Muted | `#A79BC4` | `#C4B5A5` gris clair |
| Texte sur accent | `#FFFFFF` | `#0D1B2A` navy sur orange |
| Typo titres | Cairo | Playfair Display (lat.) / Cairo (ar.) |
| Typo corps | Tajawal | Inter (lat.) / Tajawal (ar.) |
| Spring | damping 200 (overshoot léger) | damping 240 — **aucun rebond** |
| Générique 3D | 150 frames (5 s) | 90 frames (**< 3 s**) |

Inchangés : couleurs scientifiques (biologie `#3DDC97`, géologie `#FFB703`,
hormone `#FF6EC7`, génétique `#22D3EE`, anatomie `#FF9E6B`, immunité,
neuro, muscle), easing `cubic-bezier(0.22,1,0.36,1)` (déjà conforme
ease-out-expo), tailles de texte, structure des schémas JSON, composants
Remotion (ils lisent le thème — la couleur se propage automatiquement).

## 5. Règles charte à respecter dans toute nouvelle production

1. Répartition : 62 % navy / 20 % crème / 8 % blanc / 10 % orange.
2. L'orange est réservé à l'essentiel (nœud, badge chapitre, CTA) — un seul
   accent fort par écran.
3. Jamais de texte orange sur fond clair (2,7:1) ; le gris clair ne porte
   jamais de texte.
4. Le dégradé chaud `#FF6B2B→#FFB347` n'existe que dans le « AI » du
   logotype et les barres de progression.
5. Motif circuit ≤ 15 % de surface, angles 90°, un nœud = une idée.
6. Le violet `#A63CF2` (v2.7) est interdit — `brand_check.py` le détecte.
