import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { DiagramLabel } from "../../components/DiagramLabel";
import { TransitionStack } from "../../components/TransitionStack";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  RADIUS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../../theme";

/**
 * S07 — Contexte — médaillon écosystème (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : médaillon circulaire d'écosystème tunisien stylisé plat,
 * filet Orange 100 3 px, sans halo derrière, ancré dans le territoire tunisien
 * sur fond Navy 100.
 */
const BEATS = {
  medalAt: 4,
  medalFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S07Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const medalIn = interpolate(frame, [BEATS.medalAt, BEATS.medalAt + BEATS.medalFade], [0, 1], {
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
            title="Écosystème tunisien — ancrage local"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.medalFade}
            rise={0}
            underline
            delay={BEATS.medalAt}
          />

          {/* Médaillon circulaire plat : aplat Navy 85, filet Orange 100 3 px */}
          <div
            style={{
              position: "relative",
              width: 260,
              height: 260,
              opacity: medalIn,
              transform: `scale(${interpolate(medalIn, [0, 1], [0.85, 1])})`,
            }}
          >
            <svg width="260" height="260" style={{ display: "block" }}>
              <circle
                cx="130"
                cy="130"
                r="100"
                fill={COLORS.bg.surface}
                stroke={COLORS.brand.primary}
                strokeWidth={3}
              />
              <circle cx="130" cy="130" r="24" fill={COLORS.brand.primary} />
            </svg>
          </div>

          <DiagramLabel
            x={50}
            y={78}
            text="Oasis — motif scientifique tunisien"
            term="Ancrage local"
            side="right"
            linkLength={150}
            domain="biology"
            delay={BEATS.medalAt + DUR.micro}
          />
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

export const S07_CONCEPT_META = {
  id: "test-design-v39-s07-concept",
  durationInFrames: 180,
  component: S07Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Contexte — médaillon écosystème (6,0 s, fr, LTR)",
};
