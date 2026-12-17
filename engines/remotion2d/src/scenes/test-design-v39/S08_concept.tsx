import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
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
 * S08 — Contexte — police de titre Cormorant (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : titre de section 72 px en Cormorant Garamond blanc sur
 * fond Navy 100, repli Cairo pour l'arabe, aucun effet de machine à écrire,
 * texte posé net.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S08Concept: React.FC = () => {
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
          }}
        >
          <AnimatedTitle
            title="Cormorant Garamond — titres latins"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline
            delay={BEATS.titleAt}
          />
          <div
            style={{
              opacity: titleIn,
              marginTop: SPACING.m,
              fontFamily: FONTS.body,
              fontSize: TEXT_SIZES.caption,
              color: COLORS.text.secondary,
              textAlign: "center",
              maxWidth: 900,
            }}
          >
            Repli arabe : Cairo · Interlignage stable, aucun effet d'attention
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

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

export const S08_CONCEPT_META = {
  id: "test-design-v39-s08-concept",
  durationInFrames: 180,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Contexte — police de titre Cormorant (6,0 s, fr, LTR)",
};
