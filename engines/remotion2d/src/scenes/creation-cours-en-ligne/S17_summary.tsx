import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ScoreCard } from "../../components/ScoreCard";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S17 — Summary : « Synthèse : ingénierie et tutorat » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle : fond Navy 100 plat + carte ScoreCard récapitulative avec
 * titre « Retenir : ingénierie, production, tutorat, déploiement » et trois
 * puces « Ingénierie / Production / Tutorat » (Orange 100), un point à la fois.
 * Panneau opaque, aucun halo, aucun effet élastique.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   carte : titre présent, puis puces apparaissant une à la fois avec le
 *   stagger officiel (frames ~10, 16, 22) ;
 *   sortie : fondu frames 142→150.
 */
const BEATS = {
  cardAt: 78,
  exitFade: DUR.micro, // 8 images
} as const;

export const S17Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const cardIn = interpolate(frame, [BEATS.cardAt, BEATS.cardAt + DUR.micro], [0, 1], {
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
            opacity: cardIn,
          }}
        >
          {/* Carte récapitulative — ScoreCard (titre + 3 puces, un point à la fois) */}
          <ScoreCard
            title="Retenir : ingénierie, production, tutorat, déploiement"
            points={[
              { label: "Ingénierie", domain: "biology" },
              { label: "Production", domain: "biology" },
              { label: "Tutorat", domain: "biology" },
            ]}
            domain="biology"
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

export const S17_SUMMARY_META = {
  id: "creation-cours-en-ligne-s17-summary",
  durationInFrames: 150,
  component: S17Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Summary : Synthèse ingénierie et tutorat (5.0 s, fr, LTR)",
};
