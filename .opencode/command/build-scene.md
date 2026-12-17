# Commande — /build-scene Sxx

## Objet
Construire une seule scène (Remotion, Manim ou Blender) à partir de son digest enrichi, sans toucher aux autres scènes (philosophie « scène = unité indépendante », R4).

## Syntaxe
```
/build-scene S06
```

## Déroulement (exécuté par le moteur concerné)

1. **Lecture du contexte** : `python scripts/plan_brief.py output/<slug> --scene S06`
   - Récupère `scene`, `neighborScenes.previous/next`, `incoming_context`, `outgoing_context`, `scienceDefinitions`, `budget`.
   - Vérifie que `storyboardHash` correspond au brief actuel (sinon : régénérer le brief d'abord).
2. **Contexte pédagogique (C3)** : si disponible, lire `curriculum_blueprint.md`, `pedagogical_blueprint.md` et `narrative_architecture.md` pour connaître le rôle de la scène, ses concepts, faits et contrats de transition.
3. **Vérification scientifique (P1)** : confirmer que chaque terme/fait affiché à l'écran a une définition dans `scienceDefinitions` (issue de lesson.json). Aucun fait hors lesson.json.
4. **Vérification de continuité (P6/P7)** : respecter `activeVisualRefs` entrant, `establishedConcepts`, `prerequisites`, et le miroir des transitions avec S05/S07.
5. **Génération** : produire `scenes/S06-*/scene.json` + le code du moteur (Remotion .tsx, Manim scene.py, ou Blender bpy).
6. **Validation** : `python scripts/validate.py scenes/S06-*/scene.json` puis `npm run verify` (Remotion uniquement).

## Rétrocompatibilité (R3)
Si le projet n'a pas de `continuity.json` ni de blueprints pédagogiques, le digest fonctionne quand même (champs optionnels). Le comportement actuel est inchangé.

## Portes
- Avant construction : approbation du storyboard (si `--only Sxx`, approbation scoped sur Sxx).
- Après construction : `validate.py` au vert, `brand_check.py --strict` au vert.
