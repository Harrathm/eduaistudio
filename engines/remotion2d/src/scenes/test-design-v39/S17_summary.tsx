import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ScoreCard } from "../../components/ScoreCard";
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
 * S17 — Synthèse — carte récapitulative (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : carte récapitulative claire sur Navy 100 : 3 points
 * essentiels, chacun précédé d'une pastille Orange 100, chiffres clés en
 * Orange 60.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro,
  cardAt: 14,
  exitFade: DUR.micro,
} as const;

export const S17Summary: React.FC = () => {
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
            title="Synthèse — 3 points essentiels"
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
              opacity: frame >= BEATS.cardAt ? 1 : 0,
              transform: `translateY(${interpolate(
                frame - BEATS.cardAt,
                [0, DUR.micro],
                [14, 0],
                { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
              )}px)`,
            }}
          >
            <ScoreCard
              title="Ce qu'il faut retenir"
              points={[
                { label: "Fond Navy 100 à plat", value: "0 dégradé" },
                { label: "Accent Orange 100 unique", value: "1 par écran" },
                { label: "Polices de la charte", value: "2 familles" },
              ]}
              domain="biology"
              delay={BEATS.cardAt}
            />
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

export const S17_SUMMARY_META = {
  id: "test-design-v39-s17-summary",
  durationInFrames: 180,
  component: S17Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — carte récapitulative (6,0 s, fr, LTR)",
};
