# Aperçu du scénario — identify-and-access-management

Format: **lesson-full** · Langue: **en** (en-GB, 150 wpm, LTR) · Durée totale: **378.0 s (6:18)** · Mots du commentaire: **906** · Moteurs: **11 × Remotion, 0 × Manim, 0 × Blender** · Scènes: **S01–S11, sans fossé**

| Scène | Titre | Type | Moteur | Départ | Durée | Résumé visuel |
|:---:|:---|:---|:---|:---:|:---:|:---|
| S01 | Hook: 90% of breaches start with stolen credentials | hook | remotion | 0.0 | 12.0 | Compteur 0→90 %, bouclier orange pulsant, titre cinétique sur fond kaki #0D1B2A |
| S02 | Objectives: what you will master in this lesson | objectives | remotion | 12.0 | 20.5 | Carte de vérification 6 objectifs, cases orange, puces chapitres C1–C4 |
| S03 | Foundations: identity, authentication, authorization | concept | remotion | 32.5 | 44.5 | Écran divisé: badge à la porte (authN) / carte-clé qui ouvre des portes précises (authZ) |
| S04 | Authentication vs. authorization — separate steps | comparison | remotion | 77.0 | 45.0 | Comparaison côte à côte: prouve qui vous êtes / ce auquel vous accédez, exemple étudiant vs enseignant |
| S05 | Authentication factors: know, have, are | concept | remotion | 122.0 | 44.5 | Trois badges empilés savoir/posséder/être qui s'allument, code à usage unique à l'écran |
| S06 | MFA in action: password plus one-time code | process | remotion | 166.5 | 44.5 | Flux de connexion: identifiant/mot de passe → téléphone → code → coche verte / croix rouge |
| S07 | RBAC and least privilege: minimum keys | comparison | remotion | 211.0 | 44.5 | Porte-clés par rôle (admin/enseignant/étudiant), curseur retire les clés superflues |
| S08 | Knowledge check | quiz | remotion | 255.5 | 26.5 | QuizCard: question + 4 options, révélation de la réponse B après pause |
| S09 | Identity provider and SSO: one login, many services | process | remotion | 282.0 | 44.5 | Flux Utilisateur → IdP → jeton → services (portail, bibliothèque, notes, messagerie) |
| S10 | Summary map: five IAM essentials | summary | remotion | 326.5 | 39.5 | Carte récapitulative 5 nœuds avec idées reçues barrées |
| S11 | Outro: keep your access safe | outro | remotion | 366.0 | 12.0 | Logo EDUAI, appel à l'abonnement, teasing de la prochaine leçon |

## Détails par scène

### S01 — Hook (0.0 – 12.0 s, 26 mots)
- **Visuel**: fond #0D1B2A, bouclier #FF6B2B pulsant, compteur montant vers 90 %, logotype EDUAI Learning en bas à droite, titre cinétique.
- **Texte à l'écran**: "90% of breaches start with stolen credentials"
- **Commentaire**: "Ninety percent of breaches today start with stolen credentials. Who are you — and what exactly are you allowed to do in any system at all?"
- **Continuité**: ouverture (pas de prérequis) → transmet le cadrage "qui / quoi" à S02. Fait F04 (confiance faible, signalé dans lesson.json).

### S02 — Objectives (12.0 – 32.5 s, 48 mots)
- **Visuel**: carte "By the end of this lesson", 6 lignes objectives avec coches, puces C1–C4.
- **Texte à l'écran**: "By the end: IAM, authn vs authz, MFA, RBAC, least privilege, SSO"
- **Commentaire**: définit IAM, sépare authN/authZ, compare MFA/RBAC/least privilege/SSO.
- **Continuité**: reçoit de S01 → annonce les chapitres C1–C4 à S03.

### S03 — C1 Foundations (32.5 – 77.0 s, 108 mots)
- **Visuel**: écran divisé, étiquettes Identification / Authentification / Autorisation / Identité numérique en lower thirds.
- **Texte à l'écran**: "Authentication = who you are; Authorization = what you may do"
- **Commentaire**: définitions de lesson.json, pas séquentiels, identité numérique.
- **Continuité**: reçoit de S02 → alimente la comparaison de S04 (F01).

### S04 — C1 Comparison (77.0 – 122.0 s, 109 mots)
- **Visuel**: ComparisonSplit gauche "AuthN — prove who you are", droite "AuthZ — what you may access", exemple étudiant/enseignant.
- **Texte à l'écran**: "Prove who you are — then check what you may do"
- **Commentaire**: réfute l'idée reçue "même étape"; privilégie le retrait des droits au changement de rôle.
- **Continuité**: reçoit de S03 → préfigure les rôles de S07 (F01).

### S05 — C2 Factors (122.0 – 166.5 s, 108 mots)
- **Visuel**: trois badges savoir / posséder / être qui s'allument à la suite, code OTP sur téléphone.
- **Texte à l'écran**: "MFA: something you know + have + are"
- **Commentaire**: trois catégories de facteurs, MFA = deux facteurs indépendants minimum, mot de passe seul insuffisant (F02).

### S06 — C2 MFA flow (166.5 – 211.0 s, 108 mots)
- **Visuel**: SmartArrow: formulaire → téléphone (code) → formulaire → coche verte / croix rouge, expiration à 30 s.
- **Texte à l'écran**: "Two independent factors block stolen passwords"
- **Commentaire**: démonstration complète d'une connexion MFA, canaux indépendants.
- **Continuité**: reçoit de S05 → prépare les risques de privilèges excessifs de S07 (F02).

### S07 — C3 RBAC/least privilege (211.0 – 255.5 s, 108 mots)
- **Visuel**: porte-clés par rôle, curseur qui retire les clés superflues jusqu'au minimum.
- **Texte à l'écran**: "Least privilege: only the access needed for the task"
- **Commentaire**: RBAC, privilège minimum, révision des droits à chaque changement de rôle (F03).
- **Continuité**: reçoit de S03 et S04 → prépare le quiz S08 et le chapitre SSO S09.

### S08 — Quiz (255.5 – 282.0 s, 62 mots)
- **Visuel**: QuizCard: "Which step answers 'what may you do?'", options A authN / B authZ / C identification / D SSO, réponse B dévoilée après pause.
- **Texte à l'écran**: "Quiz: which step answers 'what may you do?'"
- **Commentaire**: question, pause, réponse B avec justification (F01).
- **Continuité**: reçoit de S03, S04, S07 → la réponse "autorisation" relie à S09.

### S09 — C4 IdP/SSO (282.0 – 326.5 s, 108 mots)
- **Visuel**: flux Utilisateur → IdP → jeton → quatre services connectés; jeton valide pour tous.
- **Texte à l'écran**: "SSO: log in once at the IdP, access many services"
- **Commentaire**: une connexion à l'IdP, jeton accepté par plusieurs services, moins de réutilisation de mots de passe (F05).

### S10 — Summary (326.5 – 366.0 s, 95 mots)
- **Visuel**: SummaryMap 5 nœuds: identifier → authentifier → autoriser → MFA → privilège minimum → SSO, idées reçues barrées.
- **Texte à l'écran**: "IAM essentials: identify, authenticate, authorize, MFA, least privilege, SSO"
- **Commentaire**: récap des 5 essentiels, risques (identifiants volés, privilèges excessifs), corrections (MFA, révisions, privilège minimum).
- **Continuité**: reçoit de S03–S07, S09 → transmet au CTA de sortie S11.

### S11 — Outro (366.0 – 378.0 s, 26 mots)
- **Visuel**: logo EDUAI pulsant, carte abonnement, teasing "prochaine leçon: IAM risks and mitigations".
- **Texte à l'écran**: "Subscribe — next lesson: IAM risks and mitigations"
- **Commentaire**: phrase résumée "know who is in, and limit what they can do", appel à l'abonnement.

**Moteurs**: tout Remotion (aucun Manim, aucun Blender — tous les concepts de lesson.json suggèrent remotion). **Conformité**: validate.py OK (0 échecs), Continuity Engine OK (graphe acyclique, pas d'erreur).
