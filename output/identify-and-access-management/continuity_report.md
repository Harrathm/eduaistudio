# Rapport de continuité — EDUAI Continuity Engine

- **Slug** : identify-and-access-management
- **Langue** : en
- **Nombre de scènes** : 11
- **Durée totale** : 378.0 s
- **Scènes avec prerequisites** : 10
- **Scènes sans incoming_context** : 0
- **Graphe cyclique** : False
- **Continuité validée** : True

## Erreurs
- Aucune erreur

## Avertissements
- ⚠️ S01: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S02: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S04: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S05: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S06: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S07: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S08: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S09: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S10: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification

## Graphe de dépendances (scène → dépendants)
- **S01** → dépendants: [S02] | prerequisites: [—]
- **S02** → dépendants: [S03] | prerequisites: [S01]
- **S03** → dépendants: [S04, S05, S07, S08, S09, S10] | prerequisites: [S02]
- **S04** → dépendants: [S07, S08, S09, S10] | prerequisites: [S03]
- **S05** → dépendants: [S06, S10] | prerequisites: [S03]
- **S06** → dépendants: [S10] | prerequisites: [S05]
- **S07** → dépendants: [S08, S09, S10] | prerequisites: [S03, S04]
- **S08** → dépendants: [—] | prerequisites: [S03, S04, S07]
- **S09** → dépendants: [S10] | prerequisites: [S03, S04, S07]
- **S10** → dépendants: [S11] | prerequisites: [S03, S04, S05, S06, S07, S09]
- **S11** → dépendants: [—] | prerequisites: [S10]
