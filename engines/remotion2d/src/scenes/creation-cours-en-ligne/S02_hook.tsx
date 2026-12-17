import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S02 — Hook : « Un PDF en ligne n'est pas un cours » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + badge « Programme officiel tunisien »
 * en haut à gauche (panneau Navy 85, filet Orange 30) + titre Playfair 72 blanc
 * centré souligné d'un trait Orange 100 (3 px). Aucun halo, ombre ou dégradé.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   badge : fondu 8 images (frames 2→10) ;
 *   titre : fondu croisé 8 images (frames 10→18) puis trait Orange 100 ;
 *   sortie : fondu sur les 8 dernières images (frames 172→180).
 */
const BEATS = {
  badgeAt: 2,
  badgeFade: DUR.micro, // 8 images
  titleAt: 10, // prend le relais dès que le badge est posé
  titleFade: DUR.micro, // 8 images (fondu croisé)
  exitFade: DUR.micro, // 8 images (transitions.out = fade)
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
        chapter={null}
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
            alignItems: "flex-start",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
          }}
        >
          {/* Badge en haut à gauche — panneau opaque, puce d'accent */}
          <ChipRow
            chips={["Programme officiel tunisien"]}
            domain="biology"
            delay={0}
            align="left"
            size={TEXT_SIZES.chip}
          />
          <div
            style={{
              opacity: badgeIn,
              transform: `translateY(${interpolate(badgeIn, [0, 1], [12, 0])}px)`,
              marginTop: SPACING.s,
            }}
          />

          {/* Titre — Playfair 72 blanc, centré, trait Orange 100 (3 px) */}
          <div style={{ flex: 1, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <AnimatedTitle
              title="Un PDF en ligne n'est pas un cours"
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
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <AbsoluteFill
        style={{
          position: "absolute",
          inset: 0,
          pointerEvents: "none",
        }}
      >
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
            }}
          />
        ) : null}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const S02_HOOK_META = {
  id: "creation-cours-en-ligne-s02-hook",
  durationInFrames: 180,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Hook : Un PDF en ligne n'est pas un cours (6.0 s, fr, LTR)",
};
