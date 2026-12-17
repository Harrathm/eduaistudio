import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S19 — Boucle métriques et itération (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * quatre badges de boucle métriques « Utilisation / Analyse / amélioration / Partage »
 * (ChipRow, stagger 6) + texte crème. Panneau opaque, aucun halo, aucun effet élastique.
 *
 * Animation (ease-out-expo, pas de rebond, stagger 6) :
   badges : apparition séquentielle un badge à la fois (frames ~10, 16, 22, 28) ;
   sortie : fondu frames 142→150.
 */
const BADGES = [
  "Utilisation",
  "Analyse",
  "Amélioration",
  "Partage",
];

const BEATS = {
  chipsAt: 10,
  exitFade: DUR.micro, // 8 images
} as const;

export const S19Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const chipsIn = interpolate(frame, [BEATS.chipsAt, BEATS.chipsAt + DUR.micro], [0, 1], {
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
            opacity: chipsIn,
          }}
        >
          {/* Quatre badges de boucle métriques, apparition séquentielle stagger 6 (intégré à ChipRow) */}
          <ChipRow
            chips={BADGES}
            domain="biology"
            delay={BEATS.chipsAt}
            align="center"
            size={TEXT_SIZES.label}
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

export const S19_SUMMARY_META = {
  id: "creation-cours-en-ligne-s19-summary3",
  durationInFrames: 150,
  component: S19Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Summary : Boucle métriques et itération (5.0 s, fr, LTR)",
};