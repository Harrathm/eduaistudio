import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S04 — Hook : « Annonce des cinq piliers » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair 72 blanc centré +
 * cinq puces numérotées (ChipRow) apparaissant l'une après l'autre avec
 * le stagger officiel (6 images). Panneaux opaques, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   puces : apparition séquentielle stagger 6 à partir de la frame 10 ;
 *   sortie : fondu sur les 8 dernières images (frames 142→150).
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  chipsAt: 10,
  exitFade: DUR.micro, // 8 images
} as const;

export const S04Hook: React.FC = () => {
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
          {/* Titre — Playfair 72 blanc, centré (6 mots ≤ 12) */}
          <AnimatedTitle
            title="Les cinq piliers du cours en ligne"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Cinq puces numérotées, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["1 Conception", "2 Production", "3 Accès", "4 Tutorat", "5 Déploiement"]}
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

export const S04_HOOK_META = {
  id: "creation-cours-en-ligne-s04-hook3",
  durationInFrames: 150,
  component: S04Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Hook : Annonce des cinq piliers (5.0 s, fr, LTR)",
};
