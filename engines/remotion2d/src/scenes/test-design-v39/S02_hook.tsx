import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { BadgePanel } from "../../components/BadgePanel";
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
 * S02 — Accroche — badge programme officiel (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : colonne centrale — badge « Programme Officiel Tunisien »
 * sur panneau Navy 85 avec filet Orange 30 et fanion officiel, texte blanc,
 * sur fond Navy 100 plat.
 */
const BEATS = {
  badgeAt: 2,
  badgeFade: DUR.micro, // 8 images
  titleAt: 12,
  titleFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images (transitions.out = slide)
} as const;

export const S02Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const badgeIn = interpolate(frame, [BEATS.badgeAt, BEATS.badgeAt + BEATS.badgeFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Présentation du studio"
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
          <div
            style={{
              opacity: badgeIn,
              transform: `translateY(${interpolate(badgeIn, [0, 1], [16, 0])}px)`,
            }}
          >
            <BadgePanel
              title="Programme Officiel Tunisien"
              subtitle="Crédibilité et conformité du design EDUAI"
              domain="biology"
              delay={0}
              dir="ltr"
            />
          </div>
          <AnimatedTitle
            title="Pourquoi un nouveau design EDUAI ?"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline
            delay={BEATS.titleAt}
          />
        </div>
      </SceneShell>

      {/* transitions.in = slide — panneau Navy qui entre par la droite */}
      <TransitionStack kind="slide" direction="in" duration={BEATS.badgeFade} />

      {/* transitions.out = slide — volet de sortie en fin de scène */}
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

export const S02_HOOK_META = {
  id: "test-design-v39-s02-hook",
  durationInFrames: 180,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Accroche — badge programme officiel (6,0 s, fr, LTR)",
};
