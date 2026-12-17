import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S13 — Process : « Droit d'auteur et licences Creative Commons » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * quatre conditions Creative Commons numérotées (ChipRow, stagger 6) :
 * « 1 Attribution / 2 Partage à l'identique / 3 Pas d'usage commercial /
 * 4 Pas de modification ». Panneau opaque, aucun halo.
 * Aucune icône : « creative-commons » n'existe pas dans assets/icons/ (écart noté, R8).
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   conditions : apparition séquentielle stagger 6 (frames 12, 18, 24, 30) ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  chipsAt: 12,
  exitFade: DUR.micro, // 8 images
} as const;

export const S13Process: React.FC = () => {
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
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
            gap: SPACING.m,
          }}
        >
          {/* Titre — Playfair 72 blanc, centré (5 mots ≤ 12) */}
          <AnimatedTitle
            title="Licences Creative Commons : partager légalement"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Quatre conditions Creative Commons, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["1 Attribution", "2 Partage à l'identique", "3 Pas d'usage commercial", "4 Pas de modification"]}
            domain="biology"
            delay={BEATS.chipsAt}
            align="center"
            size={TEXT_SIZES.chip}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S13_PROCESS_META = {
  id: "creation-cours-en-ligne-s13-process4",
  durationInFrames: 180,
  component: S13Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Droit d'auteur et licences Creative Commons (6.0 s, fr, LTR)",
};
