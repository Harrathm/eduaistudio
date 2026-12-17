import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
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
 * S20 — Synthèse — transition vers CTA (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : dernière puce de synthèse apparue, fond Navy 100 stable,
 * préparation à l'écran de fin, aucun mouvement résiduel.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro,
  chipAt: 14,
  exitFade: DUR.micro,
} as const;

export const S20Summary: React.FC = () => {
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
          <AnimatedTitle
            title="Prêt pour l'appel à l'action"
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
              opacity: frame >= BEATS.chipAt ? 1 : 0,
              transform: `translateY(${interpolate(
                frame - BEATS.chipAt,
                [0, DUR.micro],
                [14, 0],
                { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
              )}px)`,
            }}
          >
            <ChipRow
              chips={["Synthèse complète"]}
              domain="biology"
              delay={BEATS.chipAt}
              align="center"
              size={TEXT_SIZES.chip}
              dir="ltr"
            />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      {/* transitions.out = slide */}
      {frame >= durationInFrames - BEATS.exitFade ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: COLORS.bg.deep,
            transform: `translateX(${interpolate(
              frame,
              [durationInFrames - BEATS.exitFade, durationInFrames],
              [0, 100],
              { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
            )}%)`,
            transformOrigin: "right",
            pointerEvents: "none",
          }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

export const S20_SUMMARY_META = {
  id: "test-design-v39-s20-summary",
  durationInFrames: 180,
  component: S20Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — transition vers CTA (6,0 s, fr, LTR)",
};
