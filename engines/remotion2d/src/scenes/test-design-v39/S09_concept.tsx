import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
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
 * S09 — Contexte — police de corps DM Sans (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : corps de texte DM Sans crème sur fond Navy 100, repli
 * Tajawal pour l'arabe, interligne 1,45, pas plus de 12 mots par élément
 * textuel.
 */
const BEATS = {
  bodyAt: 4,
  bodyFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S09Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const bodyIn = interpolate(frame, [BEATS.bodyAt, BEATS.bodyAt + BEATS.bodyFade], [0, 1], {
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
          <div
            style={{
              opacity: bodyIn,
              transform: `translateY(${interpolate(bodyIn, [0, 1], [14, 0])}px)`,
              fontFamily: FONTS.body,
              fontSize: TEXT_SIZES.label,
              color: COLORS.text.secondary,
              lineHeight: 1.45,
              textAlign: "center",
              maxWidth: 860,
            }}
          >
            Le corps et l'interface utilisent DM Sans, avec Tajawal comme
            repli pour l'arabe.
          </div>
          <div
            style={{
              opacity: bodyIn,
              fontFamily: FONTS.body,
              fontSize: TEXT_SIZES.caption,
              color: COLORS.text.muted,
            }}
          >
            Interligne 1,45 · ≤ 12 mots par élément · aplat crème sur navy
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

export const S09_CONCEPT_META = {
  id: "test-design-v39-s09-concept",
  durationInFrames: 180,
  component: S09Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Contexte — police de corps DM Sans (6,0 s, fr, LTR)",
};
