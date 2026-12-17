# Commande — /visual-bible

## Objet
Produit la bible de continuité visuelle de la leçon et annote le storyboard avec les visualRefs.

## Syntaxe
```
/visual-bible <slug>
```

## Déroulement

1. **Visual Continuity Director** — lit `storyboard.json`, `lesson.json` (champs ciblés), `config/storyboard.design.json`, `config/eduai.theme.json`, `narrative_architecture.md` → produit `output/<slug>/visual_continuity_bible.md`
   - Entrée : ~3-5 Ko (champs ciblés uniquement, pas de fichiers complets)
   - Sortie validée contre `schemas/visual-bible.schema.json`

2. **Annotations** — chaque scène du storyboard reçoit ses `visualRefs` (liste des ids Vxx qu'elle utilise)

3. **Vérification** — `python scripts/validate.py output/<slug>/visual_continuity_bible.md output/<slug>/storyboard.json`

## Rétrocompatibilité (R3)

Si le projet n'a pas encore de bible visuelle, la commande la crée sans modifier les fichiers existants. Les projets sans `visual_continuity_bible.md` continuent de fonctionner comme avant — le contrôle C2-8 ne s'active que si une bible existe ET que des visualRefs sont présents.

## Portes

- Avant : `narrative_architecture.md` existe (pour connaître le rôle de chaque scène)
- Après : `visual_continuity_bible.md` valide contre son schéma, `storyboard.json` valide
