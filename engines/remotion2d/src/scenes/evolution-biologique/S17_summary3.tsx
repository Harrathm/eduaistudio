import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { ChipRow } from "../../components/ChipRow";
import { InsetVignette } from "../../components/InsetVignette";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S17 — Synthèse « arbre phylogénétique » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Dernière puce : reconstituer un arbre phylogénétique à partir des différences
 *   moléculaires ; miniature de l'arbre A1/A2 en encart ; calme avant le CTA.
 *
 * Animation (images, theme.ts) :
 *   ChipRow dernière puce ; InsetVignette montre l'arbre récapitulatif ;
 *   fondu préparatoire à l'outro.
 */
const BEATS = {
  fadeIn: DUR.micro,
  chipAt: 0,
  vignetteAt: 30,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Synthèse — arbre phylogénétique";
const domainAccent = COLORS.brand.primary; // Orange 100

export const S17Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Synthèse finale"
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
          {/* ChipRow dernière puce */}
          <ChipRow
            chips={["reconstituer arbre phylogénétique", "à partir des écarts moléculaires", "calme avant le CTA"]}
            domain="biology"
            dir="ltr"
            gap={SPACING.s}
            delays={[0, STAGGER, STAGGER * 2]}
          />

          {/* InsetVignette : miniature arbre A1/A2 */}
          <InsetVignette
            delay={BEATS.vignetteAt}
            duration={40}
            radius={120}
            blur={15}
            style={{
              position: "absolute",
              top: 200,
              left: 400,
            }}
          >
            <div style={{ color: COLORS.text.primary, fontSize: TEXT_SIZES.label }}>
              Arbre A1/A2
            </div>
          </InsetVignette>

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

export const S17_SUMMARY_META = {
  id: "evolution-biologique-s17-summary3",
  durationInFrames: 180,
  component: S17Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — arbre phylogénétique (6,0 s, fr, LTR)",
};