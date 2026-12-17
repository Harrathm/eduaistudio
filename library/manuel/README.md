# U9 — Banque d'images du manuel scolaire (v2.8)

> **482 images** extraites du *Manuel scolaire SVT 4ème année secondaire —
> Sciences expérimentales* (CNP Tunisie 2010), rattachées à leurs pages,
> classées par type, décrites en **français et en arabe**, et transformées
> en éléments réutilisables de la bibliothèque EDUAI Motion Studio.

## D'où viennent ces images ?

L'utilisateur a extrait les images du PDF du manuel via iLovePDF
(`ilovepdf_images-extracted.zip`, 487 fichiers). Le pipeline v2.8 les a
transformées en éléments de bibliothèque en 4 étapes vérifiables :

1. **Rattachement aux pages** — chaque image a été associée à sa page du
   manuel par empreinte perceptuelle (415/487 en correspondance directe),
   puis par corrélation croisée sur les pages rendues du PDF pour les 72
   restantes. 487/487 rattachées ; 1 doublon exact fusionné.
2. **Affectation aux chapitres** — via les plages de pages officielles du
   programme (`library/curriculum/programme-4scs.json`). Les images des
   pages d'ouverture d'axe (p.5, 81, 161, 264) sont rattachées au premier
   chapitre de l'axe.
3. **Classification VLM** — pour chaque image : type (schema, photo,
   micrographie, graphique, tableau, objet) + décision keep/drop (les 4
   décorations pures rejetées) + description française courte.
4. **Traduction arabe** — descriptions traduites en arabe scolaire avec
   glossaire scientifique imposé (النطيفة، الجريب المبيضي، الانتشار القفزي…).

## Structure

```
library/manuel/
├── IMAGES.json                     ← index maître (15 chapitres)
└── 4eme-sciences-experimentales/svt/       ← v3.9: par niveau puis matière
    └── t1-c1-fonction-reproductrice-homme/     (× 15 chapitres)
        ├── asset.json                  ← manifeste U7 (type: reference-image)
        ├── build.py                    ← générateur de plaques document
        ├── images.json                 ← registre des images du chapitre
        └── images/
            ├── p011-0049-micrographie.jpg
            └── …  (id = page + numéro d'origine + type)
```

> **v3.9 — U11 (Textbook Scanner)**: de nouveaux manuels scannés (arabe ou
> français) entrent par `engines/textbook-scanner/scan.py` dans la même
> arborescence — `manuel/<niveau>/<matière>/<chapitre>/` — après une porte
> d'annotation complète (desc fr/ar + type par image) et la validation
> `library.py`. Commande orchestratrice : `/scan-textbook`.

Chaque image est enregistrée avec : `id`, `file`, `page` (+ `pages` si
l'image apparaît sur plusieurs pages), `type` (fr + ar), `desc` (fr + ar),
`size`.

## Utilisation

### CLI dédié — `scripts/manuel_images.py`

```powershell
# chercher
python scripts/manuel_images.py list --q spermato
python scripts/manuel_images.py list --theme t5 --type micrographie
python scripts/manuel_images.py list --page 34
python scripts/manuel_images.py info p034-0153-schema
python scripts/manuel_images.py stats

# générer une plaque prête au rendu dans un dossier de leçon
python scripts/manuel_images.py plate p034-0153-schema --to output/lecon-2/assets
```

### Plaque document 3D (Blender)

Chaque chapitre possède un `build.py` qui transforme n'importe quelle
image en **plaque document EDUAI** : cadre métallique violet profond,
liseré argenté, image auto-émissive (lisible même en Cycles CPU), badge
de page, barre de légende + source, marque de la chaîne, halo arrière —
et une apparition animée optionnelle (48 frames).

```powershell
cd library/manuel/t1-c2-fonction-reproductrice-femme
blender --background --python build.py -- --list
blender --background --python build.py -- --preview --engine cycles
blender --background --python build.py -- --image p034-0153-schema --preview --engine cycles
blender --background --python build.py -- --image p034-0153-schema --animate --preview --engine cycles
```

Constructeur paramétrique : `engines/blender/library/plates.py` →
`build_reference_plate(image_path, caption, page, …)` + `setup_plate_scene()`.

### Dans Remotion / Manim

Les jpg sont directement exploitables : copier vers `public/` et
`staticFile()`, ou `<img href>` en SVG. Citez toujours l'id de l'image
(ex. `p034-0153-schema`) dans le `scene.json` pour la traçabilité.

## Règles de la banque

- **Citation obligatoire** : toute utilisation à l'écran porte la source
  « Manuel SVT 4ème Sciences expérimentales · CNP Tunisie 2010 » (la barre
  de légende de la plaque l'affiche automatiquement).
- **Usage pédagogique interne** : les images restent la propriété du CNP ;
  la chaîne EDUAI les emploie dans le cadre du commentaire pédagogique
  (cours, révisions Bac). Ne pas redistribuer la banque hors du studio.
- Les textes 3D des plaques sont en **français** (langue du manuel) ; les
  descriptions arabes vivent dans les manifestes et la recherche CLI.

## Intégration

- `scripts/library.py` connaît le type `reference-image` (validation :
  builder + manifeste `images.json` + existence de chaque fichier +
  descriptions fr/ar complètes + cohérence des compteurs).
- `library/INDEX.json` référence les 15 actifs (IDs `manuel-tXcY-images`).
- Coverage curriculum : les 15 chapitres du programme sont couverts.
