import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { LowerThird } from "../../components/LowerThird";
import { TransitionStack } from "../../components/TransitionStack";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../../theme";

/**
 * S05 — Contexte — balayage de chapitre (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : balayage de chapitre rapide (12 images, Orange 60) vers
 * titre de section 72 px en Cormorant Garamond blanc, lower third Navy 85 à
 * filet Orange 3 px sur fond Navy 100.
 */
const BEATS = {
  sweepAt: 2,
  sweepDraw: 12, // balayage Orange 60 en 12 images
  titleAt: 16,
  titleFade: DUR.micro, // 8 images
  lowerAt: 26,
  exitFade: DUR.micro, // 8 images
} as const;

export const S05Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Nouveau design typographique"
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
            gap: SPACING.l,
          }}
        >
          {/* Balayage de chapitre — trait Orange 60 tracé en 12 images */}
          <div
            style={{
              position: "relative",
              width: 320,
              height: 4,
              background: COLORS.orange.o60,
              transform: `scaleX(${interpolate(
                frame - BEATS.sweepAt,
                [0, BEATS.sweepDraw],
                [0, 1],
                { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
              )})`,
              transformOrigin: "left",
              opacity: frame >= BEATS.sweepAt ? 1 : 0,
            }}
          />

          <AnimatedTitle
            title="Contexte et vocabulaire du design"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline
            delay={BEATS.titleAt}
          />

          {/* Lower third Navy 85 à filet Orange 3 px (côté gauche en LTR) */}
          <div
            style={{
              opacity: frame >= BEATS.lowerAt ? 1 : 0,
              transition: "opacity 240ms ease",
            }}
          >
            <LowerThird
              title="Design charte 2026"
              subtitle="Navy 100 · Orange 60 · Cormorant Garamond · DM Sans"
              domain="biology"
              delay={BEATS.lowerAt}
              side="left"
            />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = slide */}
      <TransitionStack kind="slide" direction="in" duration={DUR.micro} />

      {/* transitions.out = fade */}
      {frame >= durationInFrames - BEATS.exitFade ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: COLORS.bg.deep,
            opacity: interpolate(
              frame,
              [durationInFrames - BEATS.exitFade, durationInFrames],
              [0, 1],
              { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
            ),
            pointerEvents: "none",
          }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

export const S05_CONCEPT_META = {
  id: "test-design-v39-s05-concept",
  durationInFrames: 180,
  component: S05Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Contexte — balayage de chapitre (6,0 s, fr, LTR)",
};
