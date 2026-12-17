import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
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
 * S03 — Accroche — question et chiffre clé (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : question de l'élève en très grand blanc soulignée d'un
 * trait Orange 100, puis chiffre clé en Orange 60 sur fond Navy 100. Aucun
 * texte orange sur fond clair.
 */
const BEATS = {
  questionAt: 2,
  questionFade: DUR.micro, // 8 images
  numberAt: 14, // stagger 6 images après le trait (8 + 6)
  numberFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S03Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const questionIn = interpolate(frame, [BEATS.questionAt, BEATS.questionAt + BEATS.questionFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const numberIn = interpolate(frame, [BEATS.numberAt, BEATS.numberAt + BEATS.numberFade], [0, 1], {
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
            gap: SPACING.l,
          }}
        >
          <AnimatedTitle
            title="Nouveau design : Cormorant Garamond et DM Sans"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.questionFade}
            rise={0}
            underline
            delay={BEATS.questionAt}
          />
          <div
            style={{
              opacity: numberIn,
              transform: `translateY(${interpolate(numberIn, [0, 1], [14, 0])}px)`,
            }}
          >
            <span
              style={{
                fontFamily: FONTS.heading,
                fontWeight: 800,
                fontSize: 110,
                color: COLORS.orange.o60, // Orange 60 — chiffre clé sur navy
                lineHeight: 1,
              }}
            >
              3.9.0
            </span>
            <span
              style={{
                fontFamily: FONTS.body,
                fontSize: TEXT_SIZES.caption,
                color: COLORS.text.secondary,
                marginTop: SPACING.s,
              }}
            >
              Version de la charte visuelle
            </span>
          </div>
          <SmartArrow
            direction="right"
            length={300}
            color={COLORS.brand.primary}
            delay={BEATS.numberAt}
            thickness={4}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.questionFade} />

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

export const S03_HOOK_META = {
  id: "test-design-v39-s03-hook",
  durationInFrames: 180,
  component: S03Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Accroche — question et chiffre clé (6,0 s, fr, LTR)",
};
