# Rapport de continuité — EDUAI Continuity Engine

- **Slug** : composantes-du-sol-7e-annee
- **Langue** : ar
- **Nombre de scènes** : 18
- **Durée totale** : 420.0 s
- **Scènes avec prerequisites** : 17
- **Scènes sans incoming_context** : 0
- **Graphe cyclique** : False
- **Continuité validée** : True

## Erreurs
- Aucune erreur

## Avertissements
- ⚠️ S02: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S03: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S04: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S05: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S06: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S07: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S08: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S09: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S10: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S11: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S12: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S13: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S14: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S15: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S16: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification
- ⚠️ S17: transition fade/fade sans justification narrative — préciser transition_in.justification et transition_out.justification

## Graphe de dépendances (scène → dépendants)
- **S01** → dépendants: [S02] | prerequisites: [—]
- **S02** → dépendants: [S03] | prerequisites: [S01]
- **S03** → dépendants: [S04, S06, S08, S10] | prerequisites: [S02]
- **S04** → dépendants: [S05] | prerequisites: [S03]
- **S05** → dépendants: [S06, S08, S12] | prerequisites: [S04]
- **S06** → dépendants: [S07] | prerequisites: [S05, S03]
- **S07** → dépendants: [S12] | prerequisites: [S06]
- **S08** → dépendants: [S09] | prerequisites: [S03, S05]
- **S09** → dépendants: [S10, S12] | prerequisites: [S08]
- **S10** → dépendants: [S11] | prerequisites: [S03, S09]
- **S11** → dépendants: [S12] | prerequisites: [S10]
- **S12** → dépendants: [S13] | prerequisites: [S05, S07, S09, S11]
- **S13** → dépendants: [S14] | prerequisites: [S12]
- **S14** → dépendants: [S15] | prerequisites: [S13]
- **S15** → dépendants: [S16] | prerequisites: [S14]
- **S16** → dépendants: [S17] | prerequisites: [S15]
- **S17** → dépendants: [S18] | prerequisites: [S16]
- **S18** → dépendants: [—] | prerequisites: [S17]
