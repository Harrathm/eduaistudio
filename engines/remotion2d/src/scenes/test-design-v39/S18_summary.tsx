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
 * S18 — Synthèse — chiffres clés (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : chiffres clés en Orange 60 sur fond Navy 100, sous-titres
 * synchronisés, texte DM Sans crème. Aucun texte orange sur fond clair.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro,
  n1At: 14,
  n2At: 20,
  n3At: 26,
  exitFade: DUR.micro,
} as const;

const stat = (value: string, label: string, delay: number, frame: number) => {
  const inT = interpolate(frame - delay, [0, DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <div
      key={value}
      style={{
        opacity: inT,
        transform: `translateY(${interpolate(inT, [0, 1], [14, 0])}px)`,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: SPACING.s,
      }}
    >
      <span
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: 72,
          color: COLORS.orange.o60, // Orange 60 — chiffres clés sur navy
          lineHeight: 1,
        }}
      >
        {value}
      </span>
      <span
        style={{
          fontFamily: FONTS.body,
          fontSize: TEXT_SIZES.caption,
          color: COLORS.text.secondary,
          textAlign: "center",
          maxWidth: 300,
        }}
      >
        {label}
      </span>
    </div>
  );
};

export const S18Summary: React.FC = () => {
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
            title="Navy fond · Orange 60 chiffres"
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
              display: "flex",
              gap: SPACING.xl,
              flexWrap: "wrap",
              justifyContent: "center",
            }}
          >
            {stat(
              "17,4:1",
              "Contraste blanc sur Navy 100 (AAA)",
              BEATS.n1At,
              frame,
            )}
            {stat(
              "9,8:1",
              "Contraste Orange 60 sur Navy 100 (AAA)",
              BEATS.n2At,
              frame,
            )}
            {stat(
              "≤ 12",
              "Mots par élément textuel",
              BEATS.n3At,
              frame,
            )}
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

export const S18_SUMMARY_META = {
  id: "test-design-v39-s18-summary",
  durationInFrames: 180,
  component: S18Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — chiffres clés (6,0 s, fr, LTR)",
};
