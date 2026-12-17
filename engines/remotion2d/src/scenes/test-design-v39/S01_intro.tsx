import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { HexLattice } from "../../components/HexLattice";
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
 * S01 — Générique — circuit et mortier (fr, LTR, 3,0 s / 90 images).
 *
 * Lecture visuelle : fond Navy 100 plat + trame hexagonale discrète (≤ 15 %)
 * qui s'estompe → logotype EDUAI Learning blanc posé net → titre Cormorant
 * Garamond blanc 72 px, segment AI en Orange 100. Aucun halo, aucune pulsation,
 * aucun dégradé.
 */
const BEATS = {
  logoAt: 2,
  logoFade: DUR.micro, // 8 images
  titleAt: 10,
  titleFade: DUR.micro, // 8 images
  latticeOut: 26, // trame effacée avant la sortie
  exitFade: DUR.micro, // 8 images (transitions.out = fade)
} as const;

export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const accent = domainColor("biology");

  const logoIn = interpolate(frame, [BEATS.logoAt, BEATS.logoAt + BEATS.logoFade], [0, 1], {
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
        chapter={null}
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
        texture={
          <HexLattice
            maxOpacity={0.10}
            fadeInAt={0}
            fadeInFrames={DUR.micro}
            fadeOutAt={BEATS.titleAt + BEATS.titleFade}
            fadeOutFrames={BEATS.latticeOut}
          />
        }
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
          <Img
            src={staticFile("assets/brand/logo-white.png")}
            alt="EDUAI Learning"
            style={{
              height: 130,
              width: "auto",
              display: "block",
              opacity: logoIn,
            }}
          />
          <AnimatedTitle
            title="EDUAI Motion Studio v3.9.0 — charte 2026"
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

      {/* transitions.in = fade — voile Navy sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.logoFade} />

      {/* transitions.out = fade — fondu sur les 8 dernières images */}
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

export const S01_INTRO_META = {
  id: "test-design-v39-s01-intro",
  durationInFrames: 90,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Générique — circuit et mortier — intro (3,0 s, fr, LTR)",
};
