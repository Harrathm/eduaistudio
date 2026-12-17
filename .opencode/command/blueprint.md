# Commande — /blueprint

## Objet
Orchestre le Curriculum Analyst puis le Pedagogical Designer pour produire les deux premiers blueprints du pipeline v3.9.

## Syntaxe
```
/blueprint <slug>
```

## Déroulement

1. **Curriculum Analyst** — lit `lesson.json` + U8 + U9 → produit `output/<slug>/curriculum_blueprint.md`
   - Entrée : ~2-3 Ko (champs level, subject, objectives, prerequisites, concepts, misconceptions de lesson.json)
   - Sortie validée contre `schemas/curriculum.schema.json`

2. **Pedagogical Designer** — lit `curriculum_blueprint.md` + `lesson.json` → produit `output/<slug>/pedagogical_blueprint.md`
   - Entrée : ~3-5 Ko (blueprint curriculum + misconceptions, sections, objectives de lesson.json)
   - Sortie validée contre `schemas/pedagogical.schema.json`

3. **Vérification** — `python scripts/validate.py output/<slug>/curriculum_blueprint.md output/<slug>/pedagogical_blueprint.md`

## Mode condensé (brand-standard ≈ 2:00)
Les étapes Curriculum + Pedagogical sont fusionnées en un seul `blueprint_compact.md` (template `templates/livrables/blueprint_compact.md`).

## Rétrocompatibilité (R3)
Si le projet n'a pas encore de blueprints, la commande les crée sans modifier les fichiers existants. Les projets sans blueprint continuent de fonctionner comme avant.

## Portes
- Avant : lesson.json validé par `validate.py --all`
- Après : les deux blueprints passent leur schéma respectif
