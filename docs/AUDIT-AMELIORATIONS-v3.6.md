# Audit technique & améliorations — EDUAI Motion Studio v3.6.0

> Rapport d'audit (architecte logiciel + expert Remotion/Blender/Manim + optimisation LLM)
> suivi de l'implémentation étape par étape. Méthode : exploration exhaustive → cartographie
> → audit tokens → scoring qualité → recommandations → implémentation → validation.
> Chaque constat cite son fichier. Les estimations de tokens sont des **ordres de grandeur**
> (≈4 octets/token latin, ≈2,5 octets/token arabe) — jamais des mesures d'API.

---

## 1) Résumé exécutif

L'architecture est saine : le LLM ne fait que du pilotage créatif (analyse, storyboard,
remplissage de scaffolds) et 100 % du calcul déterministe est déjà scripté (validate.py,
brand_check.py 78 contrôles, qa_check.py 8 catégories, scene-generator zéro-LLM).
Le gros gisement de tokens n'était pas les prompts mais **le contexte rechargé** :
configs complètes + exemple storyboard de 30KB passés aux agents, AGENTS.md de 24KB
chargé à chaque session, et des re-runs O(vidéo) là où O(scène) suffit (TTS, assets,
fusion tribale). **3 forces** : génération de scènes 100 % déterministe (generate.py),
double porte qualité automatique (validate + brand_check), voix/ar-TN et charte
verrouillées par code. **3 faiblesses corrigées** : échafaudage Manim cassé à la
génération, porte d'approbation globale qui bloquait l'itération d'une seule scène,
absence totale de cache à contenu (hash). **Gain de contexte estimé : −40 à −50 %**
par cycle de production complet (table §3) — sans aucune perte de qualité, les
données restant dans les fichiers que le code lit.

## 2) Cartographie du flux (cours → export)

```
lesson.json ──/storyboard──► storyboard.json ──generate.py (U4, zéro-LLM)──► scenes/Sxx-*/
     ▲        (storyboard-architect)   │  approve (humain)      │
     │ U8 curriculum.py export         │                        ├─ remotion : stub .tsx + index.ts
     │                                 │                        ├─ manim   : scene.py (EduaiScene)
brief.json ◄──plan_brief.py (v3.6)────┘                        └─ blender : scene.py (bpy headless)
 (digest ~5KB : wpm, plans, budgets,         │
  hash, index scènes — lu par tous)          ▼
     /build-scene Sxx (agent moteur, reçoit --scene Sxx au lieu du storyboard entier)
     ▼
voice/ (tts_generate.py + cache textHash v3.6 → sync.py timings mot-à-mot)
     ▼
render/scenes/Sxx.mp4 ──scripts/concat.py (v3.6)──► merged.mp4 (ffprobe Δ≤2s)
     ▼
master.py (loudnorm −16 LUFS, ducking musique, sting intro/outro) → qa_check.py (8 catégories)
     ▼
social-export (4 formats + thumbnails) — publication humaine uniquement
```

Portes : validate.py après chaque JSON · approbation storyboard · review « accepté » ·
qa_check avant export · brand_check 78 contrôles sur toute la charte.

## 3) Audit tokens — table avant/après (estimations)

| Point de consommation | Avant (octets → tokens est.) | Après | Cause | Gain |
|---|---|---|---|---|
| AGENTS.md chargé **à chaque session/agent** | 24 153 → ~7 000 tok | 15 250 → ~4 400 tok | duplication config + carte projet verbeuse | **−37 % permanent** |
| `/storyboard` (storyboard-architect) : lesson + video.properties + schema + exemple complet + rôle | ~72 000 o → ~22 000 tok | lesson + **brief.json 5,6KB** + schema + exemplaire 8,6KB + rôle ≈ 37 000 o → ~11 500 tok | configs relues + exemple 30KB comme référence de forme | **−48 % / appel** |
| `/build-scene` (motion-designer/manim/blender) : storyboard entier 30KB + COMPONENTS + rôle | ~52 000 o → ~15 000 tok | digest `--scene Sxx` ~1,5KB + brief + COMPONENTS + rôle ≈ 29 000 o → ~8 500 tok | le storyboard entier passé pour UNE scène | **−44 % / appel** |
| `config/studio.properties.json` (log upgrades append-only) | 21 267 o | 8 869 o (archivé → docs/UPGRADE-LOG.md) | croissance infinie | **−58 %** |
| `pipelines/02-storyboard.md` | 7 853 o | ~4 300 o | recopiait la table des 6 plans de la config | **−45 %** |
| TTS batch (13 scènes) | 13 appels edge-tts systématiques | scènes inchangées sautées (textHash) | pas de cache | **−0 à −92 % selon l'itération** |
| generate.py après édition storyboard | régénération manuelle scène par scène | `--changed-only` (inputHash) | pas de cache | seules les scènes modifiées |
| sync-assets (chaque dev/render) | rm+copy de 82 fichiers | copie incrémentale | pas de diffing | ~0 I/O en régime stable |
| Fusion (merged.mp4) | étape ffmpeg tribale (rédigée par l'agent) | `scripts/concat.py` CLI | tâche non créative confiée au LLM | zéro token + reproductible |
| Sortie agent (rapports) | prolixité libre | règle §11.6 : tableaux courts, pas de JSON recopié | consigne absente | −20 à −40 % sur les sorties (est.) |

**Projection cycle complet** (lesson-full 13 scènes : analyse → storyboard → 13 builds →
voix → review → rendu → master → social) : contexte cumulé estimé ~450–550K tokens avant,
~230–280K après, soit **−45 % environ**. Vérifiable avec les compteurs d'usage du fournisseur.

## 4) Scores qualité (10 axes, /10 — avant → après)

| Axe | Av. | Ap. | Justification (citations) |
|---|---|---|---|
| Architecture & séparation des responsabilités | 8 | 8,5 | generate.py déjà zéro-LLM (generate.py:19-20) ; fusion détribalisée (scripts/concat.py). Restant : compositions data-driven. |
| Schémas & validation | 8 | 9 | validate.py 10 catégories (validate.py:122-364) + schemas/brief.schema.json ajouté. Restant : `additionalProperties` ignoré par le mini-validateur (validate.py:62-106). |
| Réutilisabilité (composants/design system) | 8 | 8 | 18 composants + 30 builders + U7/U8 (AGENTS.md §3). Inchangé — déjà solide. |
| Multilingue & RTL | 8 | 8 | resolve_lang + direction par langue + polices Cairo/Tajawal/Playfair/Inter. Inchangé. |
| Rigueur scientifique | 9 | 9 | facts+confidence+sources (svt-editor.md), reviewer 70 % sur Manim/Blender (scientific-reviewer.md:69). Inchangé. |
| Rendu (caches/concurrence/preview) | 6 | 7,5 | hash scènes + cache TTS + sync-assets incrémental. Restant : concurrence Remotion non configurée, SoiNonSoi.tsx monolithe 3 630 frames contre-exemple (SoiNonSoi.tsx:20-46). |
| Erreurs/logs/reprise | 7 | 8 | concat.py : codes de sortie + liste des manquants + Δ≤2s ; TTS échecs listés. Restant : rapport d'échecs unifié inter-moteurs. |
| **Itérabilité (modifier 1 scène)** | 5 | 8 | avant : porte globale + pas de cache + fusion tribale ; après : `--only` scopé (generate.py v3.6) + `--changed-only` + concat CLI + cache TTS. Restant : SoiNonSoi. |
| Documentation & onboarding | 7 | 7,5 | AGENTS.md v3.6 cohérent avec la charte ; README/CHANGELOG à jour ; UPGRADE-LOG archivé. Restant : guide de contribution/tests. |
| Hygiène & sécurité | 7 | 7,5 | FFMPEG résolu via ffmpeg_util (master.py:325), doublon @types/react supprimé. Restant : CI, pin du lockfile. |
| **Total** | **73** | **79,5** | |

## 5) Recommandations — implémenté vs restant

### Implémenté dans cette session (v3.6.0)

**Corrections (< 1 h chacune)**
1. Échafaudage Manim cassé : `generate.py` appelait `self.eduai_title()/eduai_write()` inexistantes
   dans `EduaiScene` (eduai_style.py:101-165) → `self.title()` + `Write()` réels. Avant : `AttributeError`
   à la première exécution d'une scène générée ; après : scaffold exécutable.
2. Identité périmée : AGENTS.md §1 annonçait encore « بنفسجي v2.7 » → charte 2026 navy/orange,
   alignée sur brand_check.py:38-56.
3. `master.py:325` : `"ffmpeg"` littéral → `FFMPEG` (découverte winget/node_modules perdue).
4. `master.py` manifest : résolution/crf devinés par sous-chaîne `"1080"` → lus dans `profiles.json`
   (sortie exacte pour facebook-burned 1280×720 etc.).
5. `package.json` remotion2d : `@types/react` en double.
6. Contradiction v3.1 : storyboard-architect présentait lesson-full (6-8 min) comme structure
   obligatoire alors que brand-standard est le défaut → corrigé (structure lue dans brief).

**Moyens (0,5–1 jour)**
7. **brief.json** (`scripts/plan_brief.py` + `schemas/brief.schema.json`) : mémoire de projet
   déterministe ~5KB — implémente « persister un brief projet court au lieu de rejouer tout le
   contexte ». Staleness par hash du storyboard.
8. **Digest par scène** `--scene Sxx` : le LLM ne reçoit que la scène courante + voisins —
   le critère « scénario par scène réellement effectif » est désormais vrai pour les 3 moteurs.
9. **Cache par scène** : `inputHash` SHA-16 dans scene.json + `generate.py --changed-only` ;
   porte d'approbation scopée à `--only` ; code créatif rempli jamais écrasé sans `--force`.
10. **Cache TTS** : textHash (texte+voix+rate+pitch) dans voice.json — les timings sync des
    scènes inchangées sont préservés.
11. **concat.py** : la fusion devient un CLI vérifié (ordre storyboard, ffprobe Δ≤2s, exit codes).
12. **sync-assets.js incrémental** (mtime+size, mtime préservé — testé : 2ᵉ run = 0 copie).
13. **Exemplaire compact** `docs/exemplar-storyboard-min.json` (8,6KB vs 29,1KB) : montre la
    FORME attendue sans charger l'exemple complet.
14. **Compression** : AGENTS.md −37 %, pipelines/02 −45 %, studio.properties −58 % ;
    9 fichiers d'instruction rewirés vers le brief.

**Coût tokens positive mais qualité : aucune ajouté** — toutes les optimisations réduisent
le contexte sans réduire l'information décisionnelle (les chiffres restent dans la config que
le code lit ; les agents reçoivent le même contenu, condensé).

### Restant (structurel, non implémenté — priorisé)

| # | Recommandation | Effort | Impact attendu | Pourquoi différé |
|---|---|---|---|---|
| S1 | Compositions Remotion **data-driven** (`getInputProps` + defaultProps déjà prévu dans index.tsx:24) : rendre une scène depuis scene.json sans code | 2-3 j | preview instantané sans agent ; −1 appel LLM par scène simple | touche les 18 composants ; à faire avec tests visuels |
| S2 | Refactor du contre-exemple **SoiNonSoi.tsx** (1 649 lignes, durées en dur) en scènes de registre standard | 1-2 j | isolation réelle pour la leçon démo | risque de régression démo ; pas bloquant pour les nouveaux cours |
| S3 | **CI** (GitHub Actions) : `validate.py --all` + `brand_check.py --strict` + `eduai-verify` + `tsc` + pytest minimal | 0,5 j | régression impossible à merger | pas de dépôt distant connu (non vérifiable) |
| S4 | **Diff/patch** en sortie LLM : consigne rôle « édite seulement le bloc modifié » pour storyboards > 10 scènes | 2 h | −30 % tokens sur les révisions storyboard | à mesurer avant de généraliser |
| S5 | **Prompt caching** fournisseur (system prompt + brief stables) | 0 | −30 à −60 % sur les appels répétés | dépendance fournisseur — **non vérifiable** ici, à tester sur OpenCode/DeepSeek |
| S6 | validate.py : `additionalProperties: false` effectif dans le mini-validateur fallback | 1 h | robustesse hors jsonschema | mineur |

## 6) Plan d'action & métriques de succès

**Fait (ordre réel d'exécution)** : bug fixes → outils (plan_brief, concat, caches) →
compression instruction layer → rewiring 9 fichiers → validation complète → version 3.6.0.

**Prochaine séquence recommandée** : S3 (CI) → S6 → S4 → S1 → S2 ; S5 en parallèle dès
accès fournisseur. S1 et S2 sont parallélisables entre eux après S3.

**Métriques mesurables (à instrumenter sur la prochaine leçon réelle)** :
1. Tokens / vidéo 3 min (compteur fournisseur) : baseline estimée ~500K → cible **≤ 300K (−40 %)**.
2. Appels LLM par scène : build = 1 ; régénération scène inchangée = **0** (hash).
3. Temps « modifier une scène » (humain) : avant ≈ ré-approuver tout le storyboard + retoucher ;
   après = `--only Sxx` + concat ≈ **< 3 min d'orchestration**.
4. Taux d'échec de rendu : compter via exit codes concat/qa_check — cible < 5 %, zéro
   AttributeError sur scaffold généré (bug corrigé).

## 7) Annexes

**Analysés (preuves citées dans le rapport)** : AGENTS.md ; `.opencode/agent/*.md` (11) ;
`.opencode/command/*.md` (15) ; pipelines/01-09 ; config/{video,studio}.properties.json,
eduai.theme.json, storyboard.design.json, brand.md ; schemas/ (6+brief) ;
engines/{scene-generator/generate.py, voice/tts_generate.py+sync*.py, mastering/master.py+
qa_check.py, remotion2d (index.tsx, components, sync-assets.js, package.json, eduai-verify.mjs),
blender (templates, eduai_materials.py), manim/eduai_style.py} ; scripts/{validate.py,
brand_check.py, library.py, curriculum.py, lang_utils.py, ffmpeg_util.py} ; exemples ;
templates/ ; docs/. Inventaire complet : 337 fichiers textes mesurés (octets/lignes).

**Modifiés (v3.6.0)** : generate.py, tts_generate.py, master.py, package.json, sync-assets.js,
AGENTS.md, pipelines/02+06, studio.properties.json, video.properties.json (version), CHANGELOG,
README + 9 fichiers d'instruction rewirés. **Créés** : plan_brief.py, concat.py,
schemas/brief.schema.json, docs/exemplar-storyboard-min.json, docs/UPGRADE-LOG.md.

**Non vérifiable (dans ce sandbox)** : comportement réel des modèles OpenCode listés dans
les agents (deepseek-v4.1-flash-free, nemotron-3.5-super-vl-free) — aucune exécution LLM
réelle ; support prompt caching par fournisseur ; `tsc` (node_modules incomplets ici —
eduai-verify 8/8 PASS mais pas le typecheck) ; rendus Blender/Manim réels (moteurs absents
du sandbox — vérification statique uniquement) ; présence d'un dépôt git distant pour S3.
