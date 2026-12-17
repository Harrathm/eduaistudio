# Commande — /narrative

## Objet
Orchestre le Narrative Architect pour produire l'architecture narrative de la vidéo.

## Syntaxe
```
/narrative <slug>
```

## Déroulement

1. **Narrative Architect** — lit `curriculum_blueprint.md` + `pedagogical_blueprint.md` + `lesson.json` → produit `output/<slug>/narrative_architecture.md`
   - Entrée : ~5-8 Ko (deux blueprints + champs concepts/facts/misconceptions de lesson.json)
   - Sortie validée contre `schemas/narrative.schema.json`

2. **Vérification** — `python scripts/validate.py output/<slug>/narrative_architecture.md`

## Mode condensé (brand-standard ≈ 2:00)
Le Narrative Architect est fusionné avec les étapes précédentes dans le `blueprint_compact.md`.

## Rétrocompatibilité (R3)
Si le projet n'a pas encore d'architecture narrative, la commande la crée sans modifier les fichiers existants.

## Portes
- Avant : `curriculum_blueprint.md` et `pedagogical_blueprint.md` existent et sont valides
- Après : `narrative_architecture.md` valide contre son schéma
