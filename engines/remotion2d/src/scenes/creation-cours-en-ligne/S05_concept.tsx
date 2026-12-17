import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { SmartArrow } from "../../components/SmartArrow";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S05 — Concept : « Définition du cours en ligne (e-learning) » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + icône livre ouvert (remplacement de
 * « users » absente du kiosque — écart noté) + titre Playfair blanc centré +
 * flèche SmartArrow vers la droite (LTR) + deux pastilles « Synchrone / Asynchrone ».
 * Panneaux opaques, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   icône + titre : fondu 8 images (frames 2→10) ;
 *   flèche SmartArrow : tracé ease-out-expo (frames 10→24) ;
 *   pastilles ChipRow : apparition stagger 6 à partir de la frame 24 ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  headAt: 2,
  headFade: DUR.micro, // 8 images
  arrowAt: 10,
  arrowDur: 14,
  chipsAt: 24,
  exitFade: DUR.micro, // 8 images
} as const;

export const S05Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const headIn = interpolate(frame, [BEATS.headAt, BEATS.headAt + BEATS.headFade], [0, 1], {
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
          {/* Icône livre ouvert (remplacement « users » absente du kiosque) */}
          <Icon
            name="book-open"
            size={64}
            color={domainColor("biology")}
            style={{
              opacity: headIn,
              transform: `translateY(${interpolate(headIn, [0, 1], [12, 0])}px)`,
            }}
          />

          {/* Titre — Playfair 72 blanc, centré (5 mots ≤ 12) */}
          <AnimatedTitle
            title="Cours en ligne = enseignement à distance"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.headFade}
            rise={0}
            underline={false}
            delay={BEATS.headAt}
          />

          {/* Flèche séquentielle vers la droite (LTR) */}
          <SmartArrow
            direction="right"
            length={220}
            label="Synchrone → Asynchrone"
            color={domainColor("biology")}
            delay={BEATS.arrowAt}
          />

          {/* Deux pastilles, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["Synchrone", "Asynchrone"]}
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

export const S05_CONCEPT_META = {
  id: "creation-cours-en-ligne-s05-concept",
  durationInFrames: 180,
  component: S05Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Concept : Définition du cours en ligne (6.0 s, fr, LTR)",
};
