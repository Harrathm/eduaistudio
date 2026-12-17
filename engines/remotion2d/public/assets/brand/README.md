# Kit logo officiel — EDUAI Learning (charte 2026)

Tous les fichiers de ce dossier dérivent **exclusivement des PNG officiels
uploadés par la chaîne** (Édition 2026 : navy `#0D1B2A` + orange
`#FF6B2B→#FFB347`). Aucun logo n'est dessiné ou reconstruit par script —
l'ancien générateur vectoriel (`eduai_brand_logos.py`) a été supprimé en
v3.0.1 : ses reconstructions géométriques donnaient un rendu « fait main par
machine » qui dégradait la marque.

| Fichier | Rôle | Source officielle |
|---|---|---|
| `logo-full.png` | logo officiel navy + orange (fonds clairs / couvertures) | `eduai_logo_t.png` |
| `logo-white.png` | variante blanche + orange — **tous les fonds sombres/navy de la vidéo** (EndCard, en-têtes, miniatures, intro 3D) | `eduai_logo_white_transparent2.png` |
| `logo-black.png` | copie officielle de `logo-full.png` (usage fonds clairs) | `eduai_logo_t.png` |
| `logo-mark.png` | icône officielle (casquette-circuit) — avatar, filigrane carré | `eduai_icon_transparent.png` |
| `logo-watermark.png` | variante blanche h. 160 px — incrustation vidéo discrète | dérivée de `logo-white.png` |

## Règles d'usage (charte 2026)

- Fond navy dans la vidéo → toujours `logo-white.png` (jamais la version
  navy : contraste insuffisant sur `#0D1B2A`).
- Filigrane en cours de vidéo : `logo-watermark.png`, opacité 60 %,
  hauteur ≤ 6 % de l'écran.
- Ne jamais ré-échantillonner au-dessus de la taille source ; les PNG sont
  déjà nettoyés (défrange + rognage + RGB neutre sous l'alpha).

## Régénérer / remplacer un fichier

En cas de nouveau logo officiel, repartir toujours du PNG de la chaîne :

```bash
python scripts/eduai_brand_assets.py key <nouveau_logo.png> --slot full
python scripts/eduai_brand_assets.py key <variante_blanche.png> --slot white
python scripts/eduai_brand_assets.py key <icone.png> --slot mark
python scripts/eduai_brand_assets.py variants
python scripts/brand_check.py --strict
cd engines/remotion2d && npm run assets:sync
```

Le logo officiel reste la propriété de la chaîne EDUAI Learning — usage
interne au studio uniquement.
