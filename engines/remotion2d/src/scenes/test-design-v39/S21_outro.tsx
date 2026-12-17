import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { EndCard } from "../../components/EndCard";
import { CTAPill } from "../../components/CTAPill";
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
 * S21 — Conclusion — écran de fin stable (fr, LTR, 3,0 s / 90 images).
 *
 * Lecture visuelle : écran de fin complet stable — logo blanc EDUAI Learning,
 * pastille CTA Orange 100 à texte Navy 100, bandeau de pied avec URL
 * eduai.learning, fond Navy 100 à plat jusqu'à la dernière image.
 */
const BEATS = {
  cardAt: 2,
  cardFade: DUR.micro, // 8 images
  ctaAt: 12,
  exitFade: DUR.micro, // 8 images (transitions.out = fade)
} as const;

export const S21Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const cardIn = interpolate(frame, [BEATS.cardAt, BEATS.cardAt + BEATS.cardFade], [0, 1], {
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
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl + 40}px`,
            gap: SPACING.l,
          }}
        >
          <div
            style={{
              opacity: cardIn,
              transform: `translateY(${interpolate(cardIn, [0, 1], [16, 0])}px)`,
            }}
          >
            <EndCard
              lessonTitle="EDUAI Motion Studio v3.9.0 — charte 2026"
              dir="ltr"
              footer="eduai.learning — abonnez-vous"
            />
          </div>

          {/* Pastille CTA Orange 100 à texte Navy 100 */}
          <CTAPill text="S'abonner à EDUAI Learning" delay={BEATS.ctaAt} />

          {/* Bandeau de pied avec URL */}
          <div
            style={{
              position: "absolute",
              bottom: SPACING.l,
              left: 0,
              right: 0,
              display: "flex",
              justifyContent: "center",
              gap: SPACING.s,
              padding: `0 ${SPACING.xl}px`,
              borderTop: `1px solid ${COLORS.panel.border}`,
            }}
          >
            <span
              style={{
                fontFamily: FONTS.body,
                fontSize: TEXT_SIZES.caption - 4,
                color: COLORS.text.secondary,
              }}
            >
              EDUAI Learning
            </span>
            <span
              style={{
                fontFamily: FONTS.body,
                fontSize: TEXT_SIZES.caption - 4,
                color: COLORS.text.secondary,
                textDecoration: "underline",
              }}
            >
              eduai.learning
            </span>
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = none — entrée directe sur l'écran de fin */}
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

export const S21_OUTRO_META = {
  id: "test-design-v39-s21-outro",
  durationInFrames: 90,
  component: S21Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Conclusion — écran de fin stable (3,0 s, fr, LTR)",
};
