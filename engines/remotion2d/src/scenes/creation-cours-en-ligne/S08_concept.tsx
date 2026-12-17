import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { LowerThird } from "../../components/LowerThird";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S08 — Concept : « Objectif opérationnel observable et évaluable » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + LowerThird centré avec titre
 * « Objectif opérationnel : observable et évaluable », référence Mager 1962
 * en petit dessous, puce Orange 100 + texte Navy 100 (contraste net).
 * Icône check-circle (remplacement de « check » absente du kiosque — écart noté).
 * Panneau opaque, aucun halo.
 *
 * Animation (fondu enchaîné 8 images, pas de rebond) :
 *   carte : apparition frames 2→10 ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  cardAt: 2,
  cardFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S08Concept: React.FC = () => {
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
          {/* Carte objectif opérationnel — LowerThird, côté gauche (LTR) */}
          <LowerThird
            title="Objectif opérationnel : observable et évaluable"
            subtitle="Réf. Mager 1962 : énoncé à verbe d'action observable"
            icon="check-circle"
            domain="biology"
            side="left"
            delay={BEATS.cardAt}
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

export const S08_CONCEPT_META = {
  id: "creation-cours-en-ligne-s08-concept4",
  durationInFrames: 180,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Concept : Objectif opérationnel observable et évaluable (6.0 s, fr, LTR)",
};
