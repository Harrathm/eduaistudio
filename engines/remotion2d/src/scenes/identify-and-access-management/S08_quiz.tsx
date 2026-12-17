import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { QuizCard } from "../../components/QuizCard";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { COLORS, DUR, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S08 — Knowledge check
 * Lesson: identify-and-access-management (en, LTR) — 26.5 s / 795 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "Quiz: which step answers 'what may you do?'" (LTR, centré).
 *  - QuizCard : question + 4 options (A authentication, B authorization, C identification, D SSO).
 *  - Réponse B (autorisation) révélée après une pause, avec explication.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 26,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S08Quiz: React.FC = () => {
  const frame = useCurrentFrame();

  const titleDelay = 12;
  const quizDelay = 40;
  const revealAt = quizDelay + DUR.medium * 2; // révéler après ~120 images (4 s)

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell chapter={null} dir="ltr" showProgress>
        {/* Zoom lent sur la majeure partie de la scène */}
        <MicroCamera delay={40} duration={DUR.long * 4}>
          <div
            style={{
              position: "relative",
              width: "100%",
              height: "100%",
            }}
          >
            {/* Texte à l'écran — LTR, centré */}
            <div style={{ position: "absolute", left: 0, right: 0, top: 100, textAlign: "center" }}>
              <AnimatedTitle
                title="Quiz: which step answers 'what may you do?'"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* QuizCard — centré, LTR, options A/B/C/D */}
            <QuizCard
              question="Which step answers 'what may you do?'"
              options={["Authentication", "Authorization", "Identification", "Single sign-on"]}
              correctIndex={1}
              revealAt={revealAt}
              delay={quizDelay}
              dir="ltr"
              letters={["A", "B", "C", "D"]}
              explanation="Authentication proves who you are; authorization decides what you may do. Separate steps, checked in order."
            />
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S08_QUIZ_META = {
  id: "identify-and-access-management-s08-quiz",
  durationInFrames: 795,
  component: S08Quiz as unknown as React.FC<Record<string, unknown>>,
  description: "Knowledge check — quiz (26.5 s)",
};
