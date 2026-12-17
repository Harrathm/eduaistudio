# Documentation du licence musique — Leçon : creation-cours-en-ligne

> Copie du modèle `assets/music/music-license.template.md`, remplie avant exécution de `/master`.
> Politique du studio : aucun parcours musical n'est mis en ligne sans licence documentée (politique chaîne + protection YouTube Content ID).

## Fichier utilisé

- **Fichier** : `assets/music/bed-ambient-loop.mp3` (lit musical), `assets/music/brand-intro-sting.mp3` (intro, ≤ 3 s), `assets/music/brand-outro-sting.mp3` (outro, fin calée sur la fin de la vidéo).
- **Consommé dans** : copies `standard` et `burned`. La copie `clean` est sans musique.

## Licence

- **Type de licence** : généré dans l'étude (numpy, graines fixes, génération déterministe réutilisable) — domaine public de fait, aucun enregistrement tiers, aucune musique de bibliothèque externe.
- **Source (lien de téléchargement)** : aucune (fichier produit localement, `assets/music/`).
- **Auteur / site** : EDUAI Motion Studio (génération procédurale interne).
- **Date de production** : 2026-12-13 (date des fichiers sources `assets/music/`).

## Exigence de crédit (si la licence était CC-BY)

Non applicable : aucun crédit requis (génération interne, domaine public de fait). Aucun morceau CC-NC / CC-ND n'est utilisé (la chaîne est monétisée et le pipeline modifie l'audio : ducking / normalisation).

## Vérification avant validation

- [x] La licence autorise l'usage commercial (génération interne, pas de restriction NC).
- [x] La licence autorise la modification / le découpage / le mixage (pas de restriction ND).
- [x] Ligne de crédit prête ci-dessus si requise (non requise ici).
- [x] La boucle de lit est sans clic au cycle (48 s, boucle périodique mathématique).

## Mise en œuvre par profil (profiles.json)

- `standard` : lit -22 dB avec ducking -8 dB lié à la voix, intro -6 dB (t=0, découpé sur le panneau générique), outro -8 dB (fin calée sur la fin vidéo, fondu propre + arrêt net).
- `clean` : aucune musique (voix seule).
- `burned` : lit -20 dB avec ducking -6 dB lié à la voix, sous-titres brûlés (ASS), intro/outro identiques à `standard`.
