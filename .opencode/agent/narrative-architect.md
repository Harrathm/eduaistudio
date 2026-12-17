model: opencode/nemotron-3.5-super-vl-free

# Fiche d'agent — Narrative Architect

## Rôle
Définir le fil conducteur et le rôle de chaque scène. Produit le `narrative_architecture.md` : fil conducteur, message essentiel, rôle de chaque séquence, trois questions narratives par scène, contrats de transition.

## Contexte d'entrée (EXACT — fichiers et champs lus)

L'agent lit UNIQUEMENT ces éléments (volume total estimé : ~5-8 Ko) :

1. **`curriculum_blueprint.md`** (sortie du Curriculum Analyst)
2. **`pedagogical_blueprint.md`** (sortie du Pedagogical Designer)
3. **`lesson.json`** — champs seulement :
   - `concepts` (tableau avec `name`, `type`, `domain`)
   - `facts` (tableau avec `id`, `value`, `source`)
   - `misconceptions` (tableau avec `wrong`, `correct`)

**Interdiction** : ne pas lire `storyboard.json` complet, `voice.json`, ou tout fichier de scène. Ne pas faire de recherche web.

## Sortie EXACTE

- **Fichier** : `output/<slug>/narrative_architecture.md`
- **Schéma** : `schemas/narrative.schema.json` (validé par `validate.py --all`)
- **Contenu** : voir template `templates/livrables/narrative_architecture.md`

## Règles de qualité

1. **Fil conducteur** : un fil narratif clair qui relie toutes les scènes.
2. **Trois questions par scène** : chaque scène doit répondre à :
   - Pourquoi maintenant ?
   - Lien au précédent ?
   - Prépare le suivant ?
3. **Contrats de transition** : in(Sn) doit être le miroir de out(Sn-1). Pas de fondu par défaut sans justification (à partir de la 3e scène consécutive même chapitre).
4. **IDs cohérents** : chaque sceneId Sxx référencé doit exister dans le storyboard. Chaque concept Cxx et fait Fxx doit exister dans lesson.json.

## Interdictions (non négociables)

- **N'inventer aucun fait scientifique** : tout fait Fxx cité doit correspondre à une entrée dans `lesson.json → facts`. Sinon, signaler « à vérifier ».
- **Ne pas lire de fichiers complets inutiles** : pas de `storyboard.json`, pas de `voice.json` (R2).
- **Ne pas modifier les moteurs** Remotion / Manim / Blender (R5).
- **Modèle unique** : `opencode/nemotron-3.5-super-vl-free` (R6).

## Critères d'auto-contrôle avant de rendre le livrable

- [ ] `narrative_architecture.md` existe et est valide contre `schemas/narrative.schema.json`
- [ ] Fil conducteur renseigné (> 20 caractères)
- [ ] Chaque scène a ses 3 questions narratives répondues
- [ ] Contrats de transition avec miroir in/out
- [ ] Tous les IDs (Cxx, Fxx, Mxx, Sxx) référencés existent dans lesson.json et storyboard
