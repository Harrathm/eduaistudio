import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S16 — Synthèse « points clés (2) » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Suite de la carte récapitulative : embryons apparentés et biologie moléculaire
 *   confirment la parenté ; pastilles Orange 100 ; texte DM Sans crème.
 *
 * Animation (images, theme.ts) :
 *   ChipRow : 3 puces différentes (embryons, molécules, confirmation) avec staggered 6
 *   sortie : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  chipAt: 0,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Synthèse — points clés (2)";
const domainAccent = COLORS.brand.primary; // Orange 100

export const S16Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Synthèse de la leçon (suite)"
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
            fadeOutAt={110}
            fadeOutFrames={DUR.short}
          />
        }
      >
        {/* Filigrane arbre phylogénétique — ancêtre commun (≤ 15 %, S02→conclusion) */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            pointerEvents: "none",
            opacity: 0.10,
            zIndex: 1,
          }}
        >
          <svg width="100%" height="100%" viewBox="0 0 1000 600" style={{ display: "block" }}>
            <path
              d="M 500 520 L 500 340 Q 500 280 380 200 T 220 120"
              fill="none"
              stroke={COLORS.brand.primary}
              strokeWidth="2"
              strokeLinecap="round"
              opacity={0.5}
            />
            <path
              d="M 500 340 Q 500 280 620 200 T 780 120"
              fill="none"
              stroke={COLORS.brand.primary}
              strokeWidth="2"
              strokeLinecap="round"
              opacity={0.5}
            />
            <circle
              cx={500}
              cy={520}
              r={10}
              fill={COLORS.brand.primary}
              opacity={0.8}
            />
          </svg>
        </div>

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            gap: SPACING.l,
          }}
        >
          {/* ChipRow : 3 puces synthèse suite */}
          <ChipRow
            chips={["embryons apparentés", "biologie moléculaire", "parenté des espèces"]}
            domain="biology"
            dir="ltr"
            gap={SPACING.s}
            delays={[0, STAGGER, STAGGER * 2]}
          />

          {/* Titre */}
          <div
            style={{
              fontFamily: FONTS.heading,
              fontWeight: 800,
              fontSize: TEXT_SIZES.title,
              color: COLORS.text.primary,
              textAlign: "center",
            }}
          >
            {TITLE}
          </div>

        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S16_SUMMARY_META = {
  id: "evolution-biologique-s16-summary2",
  durationInFrames: 180,
  component: S16Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — points clés (2) (6,0 s, fr, LTR)",
};