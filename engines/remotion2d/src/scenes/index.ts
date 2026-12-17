/**
 * السجل المركزي لمشاهد Remotion.
 * كل مشهد درسي جديد يبنيه motion-designer يُضاف هنا بسطر واحد:
 *
 *   import { S03Anatomie, S03_META } from "./<slug>/S03-anatomie";
 *   SCENES.push(S03_META);
 *
 * كود المشهد يسكن: src/scenes/<slug>/Sxx-kebab.tsx
 * بياناته التعريفية تسكن: output/<slug>/scenes/Sxx-kebab/scene.json
 */
import type React from "react";
import type { SceneDefinition } from "../types";
import {
  EDUAI_DEMO_DURATION,
  EDUAI_DEMO_ID,
  EduaiDemo,
} from "../compositions/EduaiDemo";
import {
  EDUAI_STORIES_DURATION,
  EDUAI_STORIES_ID,
  EduaiStories,
} from "../compositions/EduaiStories";
import {
  SOI_NON_SOI_DURATION,
  SOI_NON_SOI_ID,
  SoiNonSoi,
} from "../compositions/SoiNonSoi";
import {
  MOTION_DEMO_DURATION,
  MOTION_DEMO_ID,
  MotionPrimitivesDemo,
} from "../compositions/MotionPrimitivesDemo";
import {
  MOTION_MODERN_DEMO_DURATION,
  MOTION_MODERN_DEMO_ID,
  MotionModernDemo,
} from "../compositions/MotionModernDemo";
import {
  SCIENCE_LAB_DEMO_DURATION,
  SCIENCE_LAB_DEMO_ID,
  ScienceLabDemo,
} from "../compositions/ScienceLabDemo";

export const SCENES: SceneDefinition[] = [
  {
    id: EDUAI_DEMO_ID,
    durationInFrames: EDUAI_DEMO_DURATION,
    component: EduaiDemo as unknown as React.FC<Record<string, unknown>>,
    description:
      "مشهد تجريبي (20 ث) يستعرض كل مكونات المكتبة في سياق درس الوظيفة التناسلية",
  },
  {
    id: EDUAI_STORIES_ID,
    durationInFrames: EDUAI_STORIES_DURATION,
    component: EduaiStories as unknown as React.FC<Record<string, unknown>>,
    description:
      "معرض المكوّنات: كل مكوّن في قطاع مستقل ببطاقة تعريف — بديل Storybook داخل بيئة Remotion نفسها",
  },
  {
    id: SOI_NON_SOI_ID,
    durationInFrames: SOI_NON_SOI_DURATION,
    component: SoiNonSoi as unknown as React.FC<Record<string, unknown>>,
    description:
      "درس brand-standard كامل (121 ث): الذات واللاذات — 22 لوحة، ألوان الشارة حصراً، أدا تونسي + موسيقى العلامة في الإتقان",
  },
  {
    id: MOTION_DEMO_ID,
    durationInFrames: MOTION_DEMO_DURATION,
    component: MotionPrimitivesDemo as unknown as React.FC<Record<string, unknown>>,
    description:
      "Demo des primitives motion v3.9 (10 s) : KineticTitle, NodeFlow, TracePath, ThresholdGauge, ChapterRail persistant",
  },
  {
    id: MOTION_MODERN_DEMO_ID,
    durationInFrames: MOTION_MODERN_DEMO_DURATION,
    component: MotionModernDemo as unknown as React.FC<Record<string, unknown>>,
    description:
      "Variante moderne/réaliste des primitives v3.9 (10 s) : fond dégradé navy, halo radial doux, cartes verre dépoli, ombres douces, transitions par mise au point",
  },
  {
    id: SCIENCE_LAB_DEMO_ID,
    durationInFrames: SCIENCE_LAB_DEMO_DURATION,
    component: ScienceLabDemo as unknown as React.FC<Record<string, unknown>>,
    description:
      "Démo du profil alternatif Science Lab (10 s) : paillasse claire, appareillage étiqueté, virage d'indicateur, appel de mesure, inset molécule CPK",
  },
];

/**
 * Bug générateur (Unit 4) : `comp_id` vaut « S01_intro » / « S07_diagram »
 * (engines/scene-generator/generate.py). Remotion n'accepte que [a-zA-Z0-9-]
 * dans un identifiant de composition, et un underscore fait échouer TOUT le
 * rendu du moteur ; « S01-intro » entrerait de plus en collision avec les
 * autres leçons. La méta de S01 porte donc déjà l'id définitif préfixé par le
 * slug de la leçon (`appareil-reproducteur-homme-s01-intro`). À corriger en
 * amont dans le générateur — signalé au directeur.
 */
import { S01Intro, S01_INTRO_META } from "./appareil-reproducteur-homme/S01_intro";
SCENES.push(S01_INTRO_META);
void S01Intro;

import { S02Hook, S02_HOOK_META } from "./appareil-reproducteur-homme/S02_hook";
SCENES.push(S02_HOOK_META);
void S02Hook;

// --- Scenes from creation-cours-en-ligne lesson (Unit 4 - hand-built) ---
// S01 and S02 were built earlier in the lesson; their IDs are already prefixed
import {
  S01Intro as S01IntroCCL,
  S01_INTRO_META as S01_INTRO_CCL_META,
} from "./creation-cours-en-ligne/S01_intro";
SCENES.push(S01_INTRO_CCL_META);

import {
  S02Hook as S02HookCCL,
  S02_HOOK_META as S02_HOOK_CCL_META,
} from "./creation-cours-en-ligne/S02_hook";
SCENES.push(S02_HOOK_CCL_META);

// Scenes S03–S07 from creation-cours-en-ligne lesson (hand-built, reusable components, IDs préfixés)
import { S03Hook, S03_HOOK_META } from "./creation-cours-en-ligne/S03_hook";
SCENES.push(S03_HOOK_META);

import { S04Hook, S04_HOOK_META } from "./creation-cours-en-ligne/S04_hook";
SCENES.push(S04_HOOK_META);

import { S05Concept, S05_CONCEPT_META } from "./creation-cours-en-ligne/S05_concept";
SCENES.push(S05_CONCEPT_META);

import { S06Concept, S06_CONCEPT_META } from "./creation-cours-en-ligne/S06_concept";
SCENES.push(S06_CONCEPT_META);

import { S07Concept, S07_CONCEPT_META } from "./creation-cours-en-ligne/S07_concept";
SCENES.push(S07_CONCEPT_META);

import { S08Concept, S08_CONCEPT_META } from "./creation-cours-en-ligne/S08_concept";
SCENES.push(S08_CONCEPT_META);

import { S09Concept, S09_CONCEPT_META } from "./creation-cours-en-ligne/S09_concept";
SCENES.push(S09_CONCEPT_META);

import { S10Process, S10_PROCESS_META } from "./creation-cours-en-ligne/S10_process";
SCENES.push(S10_PROCESS_META);

// Scenes S11–S14 from creation-cours-en-ligne lesson (hand-built, reusable components, IDs préfixés)
import { S11Process, S11_PROCESS_META } from "./creation-cours-en-ligne/S11_process";
SCENES.push(S11_PROCESS_META);

import { S12Process, S12_PROCESS_META } from "./creation-cours-en-ligne/S12_process";
SCENES.push(S12_PROCESS_META);

// import { S13Process, S13_PROCESS_META } from "./creation-cours-en-ligne/S13_process";
// SCENES.push(S13_PROCESS_META);

// import { S14Process, S14_PROCESS_META } from "./creation-cours-en-ligne/S14_process";
// SCENES.push(S14_PROCESS_META);

import { S15Process, S15_PROCESS_META } from "./creation-cours-en-ligne/S15_process";
SCENES.push(S15_PROCESS_META);

import { S16Process, S16_PROCESS_META } from "./creation-cours-en-ligne/S16_process";
SCENES.push(S16_PROCESS_META);

// import { S17Summary, S17_SUMMARY_META } from "./creation-cours-en-ligne/S17_summary";
// SCENES.push(S17_SUMMARY_META);

// Scenes S18–S22 from creation-cours-en-ligne lesson (hand-built, reusable components, IDs préfixés)
import { S18Summary, S18_SUMMARY_META } from "./creation-cours-en-ligne/S18_summary";
SCENES.push(S18_SUMMARY_META);

import { S19Summary, S19_SUMMARY_META } from "./creation-cours-en-ligne/S19_summary";
SCENES.push(S19_SUMMARY_META);

import { S20Summary, S20_SUMMARY_META } from "./creation-cours-en-ligne/S20_summary";
SCENES.push(S20_SUMMARY_META);

import { S21Outro, S21_OUTRO_META } from "./creation-cours-en-ligne/S21_outro";
SCENES.push(S21_OUTRO_META);

import { S22Outro, S22_OUTRO_META } from "./creation-cours-en-ligne/S22_outro";
SCENES.push(S22_OUTRO_META);

// --- Scène pilote S01 : evolution-biologique (id préfixé par le slug) ---
// Construit en créatif (pilote validé par l'utilisateur avant les 18 autres scènes).
// Identifiant : evolution-biologique-s01-intro (underscore interdit par Remotion).
import {
  S01Intro as S01IntroEvo,
  S01_INTRO_META as S01_INTRO_EVO_META,
} from "./evolution-biologique/S01_intro";
SCENES.push(S01_INTRO_EVO_META);
void S01IntroEvo;

// --- Scène S02 : evolution-biologique (id préfixé par le slug) ---
import {
  S02Hook as S02HookEvo,
  S02_HOOK_META as S02_HOOK_EVO_META,
} from "./evolution-biologique/S02_hook";
SCENES.push(S02_HOOK_EVO_META);
void S02HookEvo;

// --- Scène S03 : evolution-biologique (id préfixé par le slug) ---
import {
  S03Hook as S03HookEvo,
  S03_HOOK_META as S03_HOOK_EVO_META,
} from "./evolution-biologique/S03_hook";
SCENES.push(S03_HOOK_EVO_META);
void S03HookEvo;

// --- Scène S04 : evolution-biologique (id préfixé par le slug) ---
import {
  S04Concept as S04ConceptEvo,
  S04_CONCEPT_META as S04_CONCEPT_EVO_META,
} from "./evolution-biologique/S04_concept";
SCENES.push(S04_CONCEPT_EVO_META);
void S04ConceptEvo;

// --- Scène S05 : evolution-biologique (id préfixé par le slug) ---
import {
  S05Concept as S05ConceptEvo,
  S05_CONCEPT_META as S05_CONCEPT_EVO_META,
} from "./evolution-biologique/S05_concept";
SCENES.push(S05_CONCEPT_EVO_META);
void S05ConceptEvo;

// --- Scène S06 : evolution-biologique (id préfixé par le slug) ---
import {
  S06Diagram as S06DiagramEvo,
  S06_DIAGRAM_META as S06_DIAGRAM_EVO_META,
} from "./evolution-biologique/S06_diagram";
SCENES.push(S06_DIAGRAM_EVO_META);
void S06DiagramEvo;

// --- Scène S07 : evolution-biologique (id préfixé par le slug) ---
import {
  S07Diagram as S07DiagramEvo,
  S07_DIAGRAM_META as S07_DIAGRAM_EVO_META,
} from "./evolution-biologique/S07_diagram";
SCENES.push(S07_DIAGRAM_EVO_META);
void S07DiagramEvo;

// --- Scène S08 : evolution-biologique (id préfixé par le slug) ---
import {
  S08Process as S08ProcessEvo,
  S08_PROCESS_META as S08_PROCESS_EVO_META,
} from "./evolution-biologique/S08_process";
SCENES.push(S08_PROCESS_EVO_META);
void S08ProcessEvo;

// --- Scène S09 : evolution-biologique (id préfixé par le slug) ---
import {
  S09Embryologie as S09ProcessEvo,
  S09_EMBRYOLOGIE_STADE_PRECOCE_META as S09_PROCESS_EVO_META,
} from "./evolution-biologique/S09_process2";
SCENES.push(S09_PROCESS_EVO_META);
void S09ProcessEvo;

// --- Scène S10 : evolution-biologique (id préfixé par le slug) ---
import {
  S10Process3 as S10Process3Evo,
  S10_PROCESS3_META as S10_PROCESS3_EVO_META,
} from "./evolution-biologique/S10_process3";
SCENES.push(S10_PROCESS3_EVO_META);
void S10Process3Evo;

// --- Scène S11 : evolution-biologique (id préfixé par le slug) ---
import {
  S11Formula as S11FormulaEvo,
  S11_FORMULA_META as S11_FORMULA_EVO_META,
} from "./evolution-biologique/S11_formula";
SCENES.push(S11_FORMULA_EVO_META);
void S11FormulaEvo;

// --- Scène S12 : evolution-biologique (id préfixé par le slug) ---
import {
  S12Formula2 as S12Formula2Evo,
  S12_FORMULA2_META as S12_FORMULA2_EVO_META,
} from "./evolution-biologique/S12_formula2";
SCENES.push(S12_FORMULA2_EVO_META);
void S12Formula2Evo;

// --- Scène S13 : evolution-biologique (id préfixé par le slug) ---
import {
  S13Process as S13ProcessEvo,
  S13_PROCESS_META as S13_PROCESS_EVO_META,
} from "./evolution-biologique/S13_process4";
SCENES.push(S13_PROCESS_EVO_META);
void S13ProcessEvo;

// --- Scène S14 : evolution-biologique (id préfixé par le slug) ---
import {
  S14Process as S14ProcessEvo,
  S14_PROCESS_META as S14_PROCESS_EVO_META,
} from "./evolution-biologique/S14_process5";
SCENES.push(S14_PROCESS_EVO_META);
void S14ProcessEvo;

// --- Scène S15 : evolution-biologique (id préfixé par le slug) ---
import {
  S15Summary as S15SummaryEvo,
  S15_SUMMARY_META as S15_SUMMARY_EVO_META,
} from "./evolution-biologique/S15_summary";
SCENES.push(S15_SUMMARY_EVO_META);
void S15SummaryEvo;

// --- Scène S16 : evolution-biologique (id préfixé par le slug) ---
import {
  S16Summary as S16SummaryEvo,
  S16_SUMMARY_META as S16_SUMMARY_EVO_META,
} from "./evolution-biologique/S16_summary2";
SCENES.push(S16_SUMMARY_EVO_META);
void S16SummaryEvo;

// --- Scène S17 : evolution-biologique (id préfixé par le slug) ---
import {
  S17Summary as S17SummaryEvo,
  S17_SUMMARY_META as S17_SUMMARY_EVO_META,
} from "./evolution-biologique/S17_summary3";
SCENES.push(S17_SUMMARY_EVO_META);
void S17SummaryEvo;

// --- Scène S18 : evolution-biologique (id préfixé par le slug) ---
import {
  S18Outro as S18OutroEvo,
  S18_OUTRO_META as S18_OUTRO_EVO_META,
} from "./evolution-biologique/S18_outro";
SCENES.push(S18_OUTRO_EVO_META);
void S18OutroEvo;

// --- Scène S19 : evolution-biologique (id préfixé par le slug) ---
import {
  S19CTA as S19CTAEvo,
  S19_CTA_META as S19_CTA_EVO_META,
} from "./evolution-biologique/S19_outro2";
SCENES.push(S19_CTA_EVO_META);
void S19CTAEvo;

// --- Scènes from test-design-v39 lesson (design validation eduai_learning.html v3.9) ---
// IDs préfixés par le slug de la leçon (contournement du bug générateur :
// « S01_intro » contient un underscore interdit par Remotion).
// Noms locaux aliasés pour éviter les collisions avec les leçons existantes.
import {
  S01Intro as S01IntroTdV,
  S01_INTRO_META as S01_INTRO_META_TDV,
} from "./test-design-v39/S01_intro";
SCENES.push(S01_INTRO_META_TDV);
void S01IntroTdV;

import {
  S02Hook as S02HookTdV,
  S02_HOOK_META as S02_HOOK_META_TDV,
} from "./test-design-v39/S02_hook";
SCENES.push(S02_HOOK_META_TDV);
void S02HookTdV;

import {
  S03Hook as S03HookTdV,
  S03_HOOK_META as S03_HOOK_META_TDV,
} from "./test-design-v39/S03_hook";
SCENES.push(S03_HOOK_META_TDV);
void S03HookTdV;

import {
  S04Hook as S04HookTdV,
  S04_HOOK_META as S04_HOOK_META_TDV,
} from "./test-design-v39/S04_hook";
SCENES.push(S04_HOOK_META_TDV);
void S04HookTdV;

import {
  S05Concept as S05ConceptTdV,
  S05_CONCEPT_META as S05_CONCEPT_META_TDV,
} from "./test-design-v39/S05_concept";
SCENES.push(S05_CONCEPT_META_TDV);
void S05ConceptTdV;

import {
  S06Concept as S06ConceptTdV,
  S06_CONCEPT_META as S06_CONCEPT_META_TDV,
} from "./test-design-v39/S06_concept";
SCENES.push(S06_CONCEPT_META_TDV);
void S06ConceptTdV;

import {
  S07Concept as S07ConceptTdV,
  S07_CONCEPT_META as S07_CONCEPT_META_TDV,
} from "./test-design-v39/S07_concept";
SCENES.push(S07_CONCEPT_META_TDV);
void S07ConceptTdV;

import {
  S08Concept as S08ConceptTdV,
  S08_CONCEPT_META as S08_CONCEPT_META_TDV,
} from "./test-design-v39/S08_concept";
SCENES.push(S08_CONCEPT_META_TDV);
void S08ConceptTdV;

import {
  S09Concept as S09ConceptTdV,
  S09_CONCEPT_META as S09_CONCEPT_META_TDV,
} from "./test-design-v39/S09_concept";
SCENES.push(S09_CONCEPT_META_TDV);
void S09ConceptTdV;

// import {
//   S17Summary as S17SummaryTdV,
//   S17_SUMMARY_META as S17_SUMMARY_META_TDV,
// } from "./test-design-v39/S17_summary";
// SCENES.push(S17_SUMMARY_META_TDV);
// void S17SummaryTdV;

import {
  S18Summary as S18SummaryTdV,
  S18_SUMMARY_META as S18_SUMMARY_META_TDV,
} from "./test-design-v39/S18_summary";
SCENES.push(S18_SUMMARY_META_TDV);
void S18SummaryTdV;

import {
  S19Summary as S19SummaryTdV,
  S19_SUMMARY_META as S19_SUMMARY_META_TDV,
} from "./test-design-v39/S19_summary";
SCENES.push(S19_SUMMARY_META_TDV);
void S19SummaryTdV;

import {
  S20Summary as S20SummaryTdV,
  S20_SUMMARY_META as S20_SUMMARY_META_TDV,
} from "./test-design-v39/S20_summary";
SCENES.push(S20_SUMMARY_META_TDV);
void S20SummaryTdV;

import {
  S21Outro as S21OutroTdV,
  S21_OUTRO_META as S21_OUTRO_META_TDV,
} from "./test-design-v39/S21_outro";
SCENES.push(S21_OUTRO_META_TDV);
void S21OutroTdV;

// --- مشاهد مولدة آلياً (Unit 4) ---
/*
 * Scènes evolution-biologique S04–S19 : STUBS générés par Unit 4 (ids
 * underscore « S04_concept », etc. — refusés par Remotion) et motifs absents
 * (MicroCamera, InsetVignette, badgePanel/lowerThird, scoreCard, ctaPill,
 * footerBand, mascot…).
 *
 * DÉSINSCRITS TEMPORAIREMENT pour le pilote S01 uniquement : ils cassent le
 * Root (composition id invalide + erreurs tsc) et sont hors périmètre créatif.
 * À réinscrire un à un à leur build, avec des ids préfixés par le slug
 * (ex: evolution-biologique-s04-concept) — TODO générateur (comp_id underscore
 * → slug-prefixé, engines/scene-generator/generate.py).
 */

// --- Scènes composantes-du-sol-7e-annee (S01–S18) ---
// Construites en créatif (ids préfixés par le slug — les ids underscore du
// générateur sont refusés par Remotion). Noms locaux aliasés suffixe Sol.
import {
  S01Intro as S01IntroSol,
  S01_INTRO_META as S01_INTRO_META_SOL,
} from "./composantes-du-sol-7e-annee/S01_intro";
SCENES.push(S01_INTRO_META_SOL);
void S01IntroSol;

import {
  S02Objectives as S02ObjectivesSol,
  S02_OBJECTIVES_META as S02_OBJECTIVES_META_SOL,
} from "./composantes-du-sol-7e-annee/S02_objectives";
SCENES.push(S02_OBJECTIVES_META_SOL);
void S02ObjectivesSol;

import {
  S03Concept as S03ConceptSol,
  S03_CONCEPT_META as S03_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S03_concept";
SCENES.push(S03_CONCEPT_META_SOL);
void S03ConceptSol;

import {
  S04Concept as S04ConceptSol,
  S04_CONCEPT_META as S04_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S04_concept";
SCENES.push(S04_CONCEPT_META_SOL);
void S04ConceptSol;

import {
  S05Process as S05ProcessSol,
  S05_PROCESS_META as S05_PROCESS_META_SOL,
} from "./composantes-du-sol-7e-annee/S05_process";
SCENES.push(S05_PROCESS_META_SOL);
void S05ProcessSol;

import {
  S06Concept as S06ConceptSol,
  S06_CONCEPT_META as S06_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S06_concept";
SCENES.push(S06_CONCEPT_META_SOL);
void S06ConceptSol;

import {
  S07Process as S07ProcessSol,
  S07_PROCESS_META as S07_PROCESS_META_SOL,
} from "./composantes-du-sol-7e-annee/S07_process";
SCENES.push(S07_PROCESS_META_SOL);
void S07ProcessSol;

import {
  S08Concept as S08ConceptSol,
  S08_CONCEPT_META as S08_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S08_concept";
SCENES.push(S08_CONCEPT_META_SOL);
void S08ConceptSol;

import {
  S09Process as S09ProcessSol,
  S09_PROCESS_META as S09_PROCESS_META_SOL,
} from "./composantes-du-sol-7e-annee/S09_process";
SCENES.push(S09_PROCESS_META_SOL);
void S09ProcessSol;

import {
  S10Concept as S10ConceptSol,
  S10_CONCEPT_META as S10_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S10_concept";
SCENES.push(S10_CONCEPT_META_SOL);
void S10ConceptSol;

import {
  S11Process as S11ProcessSol,
  S11_PROCESS_META as S11_PROCESS_META_SOL,
} from "./composantes-du-sol-7e-annee/S11_process";
SCENES.push(S11_PROCESS_META_SOL);
void S11ProcessSol;

import {
  S12Comparison as S12ComparisonSol,
  S12_COMPARISON_META as S12_COMPARISON_META_SOL,
} from "./composantes-du-sol-7e-annee/S12_comparison";
SCENES.push(S12_COMPARISON_META_SOL);
void S12ComparisonSol;

import {
  S13Concept as S13ConceptSol,
  S13_CONCEPT_META as S13_CONCEPT_META_SOL,
} from "./composantes-du-sol-7e-annee/S13_concept";
SCENES.push(S13_CONCEPT_META_SOL);
void S13ConceptSol;

import {
  S14Formula as S14FormulaSol,
  S14_FORMULA_META as S14_FORMULA_META_SOL,
} from "./composantes-du-sol-7e-annee/S14_formula";
SCENES.push(S14_FORMULA_META_SOL);
void S14FormulaSol;

import {
  S15Formula as S15FormulaSol,
  S15_FORMULA_META as S15_FORMULA_META_SOL,
} from "./composantes-du-sol-7e-annee/S15_formula";
SCENES.push(S15_FORMULA_META_SOL);
void S15FormulaSol;

import {
  S16Quiz as S16QuizSol,
  S16_QUIZ_META as S16_QUIZ_META_SOL,
} from "./composantes-du-sol-7e-annee/S16_quiz";
SCENES.push(S16_QUIZ_META_SOL);
void S16QuizSol;

import {
  S17Summary as S17SummarySol,
  S17_SUMMARY_META as S17_SUMMARY_META_SOL,
} from "./composantes-du-sol-7e-annee/S17_summary";
SCENES.push(S17_SUMMARY_META_SOL);
void S17SummarySol;

import {
  S18Outro as S18OutroSol,
  S18_OUTRO_META as S18_OUTRO_META_SOL,
} from "./composantes-du-sol-7e-annee/S18_outro";
SCENES.push(S18_OUTRO_META_SOL);
void S18OutroSol;

// --- Scène S01 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S01Intro as S01IntroStructure,
  S01_INTRO_META as S01_INTRO_META_STRUCTURE,
} from "./la-structure-du-sol/S01_intro";
SCENES.push(S01_INTRO_META_STRUCTURE);
void S01IntroStructure;

// --- Scène S02 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S02Hook as S02HookStructure,
  S02_HOOK_META as S02_HOOK_META_STRUCTURE,
} from "./la-structure-du-sol/S02_hook";
SCENES.push(S02_HOOK_META_STRUCTURE);
void S02HookStructure;

// --- Scène S03 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S03Concept as S03ConceptStructure,
  S03_CONCEPT_META as S03_CONCEPT_META_STRUCTURE,
} from "./la-structure-du-sol/S03_concept";
SCENES.push(S03_CONCEPT_META_STRUCTURE);
void S03ConceptStructure;

// --- Scène S04 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S04Diagram as S04DiagramStructure,
  S04_DIAGRAM_META as S04_DIAGRAM_META_STRUCTURE,
} from "./la-structure-du-sol/S04_diagram";
SCENES.push(S04_DIAGRAM_META_STRUCTURE);
void S04DiagramStructure;

// --- Scène S05 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S05Diagram as S05DiagramStructure,
  S05_DIAGRAM_META as S05_DIAGRAM_META_STRUCTURE,
} from "./la-structure-du-sol/S05_diagram";
SCENES.push(S05_DIAGRAM_META_STRUCTURE);
void S05DiagramStructure;

// --- Scène S06 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S06Process as S06ProcessStructure,
  S06_PROCESS_META as S06_PROCESS_META_STRUCTURE,
} from "./la-structure-du-sol/S06_process";
SCENES.push(S06_PROCESS_META_STRUCTURE);
void S06ProcessStructure;

// --- Scène S07 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S07Process as S07ProcessStructure,
  S07_PROCESS_META as S07_PROCESS_META_STRUCTURE,
} from "./la-structure-du-sol/S07_process";
SCENES.push(S07_PROCESS_META_STRUCTURE);
void S07ProcessStructure;

// --- Scène S08 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S08Process as S08ProcessStructure,
  S08_PROCESS_META as S08_PROCESS_META_STRUCTURE,
} from "./la-structure-du-sol/S08_process";
SCENES.push(S08_PROCESS_META_STRUCTURE);
void S08ProcessStructure;

// --- Scène S09 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S09Process as S09ProcessStructure,
  S09_PROCESS_META as S09_PROCESS_META_STRUCTURE,
} from "./la-structure-du-sol/S09_process";
SCENES.push(S09_PROCESS_META_STRUCTURE);
void S09ProcessStructure;

// --- Scène S10 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S10Comparison as S10ComparisonStructure,
  S10_COMPARISON_META as S10_COMPARISON_META_STRUCTURE,
} from "./la-structure-du-sol/S10_comparison";
SCENES.push(S10_COMPARISON_META_STRUCTURE);
void S10ComparisonStructure;

// --- Scène S11 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S11Comparison as S11ComparisonStructure,
  S11_COMPARISON_META as S11_COMPARISON_META_STRUCTURE,
} from "./la-structure-du-sol/S11_comparison";
SCENES.push(S11_COMPARISON_META_STRUCTURE);
void S11ComparisonStructure;

// --- Scène S12 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S12Summary as S12SummaryStructure,
  S12_SUMMARY_META as S12_SUMMARY_META_STRUCTURE,
} from "./la-structure-du-sol/S12_summary";
SCENES.push(S12_SUMMARY_META_STRUCTURE);
void S12SummaryStructure;

// --- Scène S13 : la-structure-du-sol (id préfixé par le slug, RTL arabe) ---
import {
  S13Outro as S13OutroStructure,
  S13_OUTRO_META as S13_OUTRO_META_STRUCTURE,
} from "./la-structure-du-sol/S13_outro";
SCENES.push(S13_OUTRO_META_STRUCTURE);
void S13OutroStructure;
// --- مشاهد مولدة آلياً (Unit 4) ---
import { S01Hook, S01_HOOK_META } from "./identify-and-access-management/S01_hook";
SCENES.push(S01_HOOK_META);

import { S02Objectives, S02_OBJECTIVES_META } from "./identify-and-access-management/S02_objectives";
SCENES.push(S02_OBJECTIVES_META);

import { S03Concept, S03_CONCEPT_META } from "./identify-and-access-management/S03_concept";
SCENES.push(S03_CONCEPT_META);

import { S04Comparison, S04_COMPARISON_META } from "./identify-and-access-management/S04_comparison";
SCENES.push(S04_COMPARISON_META);

import { S05Concept as S05ConceptIam, S05_CONCEPT_META as S05_CONCEPT_IAM_META } from "./identify-and-access-management/S05_concept";
SCENES.push(S05_CONCEPT_IAM_META);
void S05ConceptIam;

import { S06Process, S06_PROCESS_META } from "./identify-and-access-management/S06_process";
SCENES.push(S06_PROCESS_META);

import { S07Comparison, S07_COMPARISON_META } from "./identify-and-access-management/S07_comparison";
SCENES.push(S07_COMPARISON_META);

import { S08Quiz, S08_QUIZ_META } from "./identify-and-access-management/S08_quiz";
SCENES.push(S08_QUIZ_META);

import { S09Process, S09_PROCESS_META } from "./identify-and-access-management/S09_process";
SCENES.push(S09_PROCESS_META);

import { S10Summary, S10_SUMMARY_META } from "./identify-and-access-management/S10_summary";
SCENES.push(S10_SUMMARY_META);

import { S11Outro, S11_OUTRO_META } from "./identify-and-access-management/S11_outro";
SCENES.push(S11_OUTRO_META);
