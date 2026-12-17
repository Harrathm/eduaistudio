import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S11 — Biologie moléculaire « 13 acides aminés » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   13 perles d'acides aminés alignées ; 10 identiques (crème) + 3 différenciées ;
 *   mise en évidence du concept de molécule homologue.
 *
 * Animation (images, theme.ts) :
 *   perles     : ChipRow 13 perles, 10 identiques + 3 différenciées, stagger 6
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  beadStagger: STAGGER,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "13 AA, 10 identiques — molécules homologues";
const domainAccent = COLORS.brand.primary; // Orange 100

// 13 perles : 10 identiques + 3 différentes
const BEADS = [
  "AA-1",
  "AA-2",
  "AA-3",
  "AA-4",
  "AA-5",
  "AA-6",
  "AA-7",
  "AA-8",
  "AA-9 diff",
  "AA-10",
  "AA-11",
  "AA-12 diff",
  "AA-13 diff",
] as unknown as string[];

export const S11Formula: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Biologie moléculaire"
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

          {/* ChipRow : 13 perles (10 identiques + 3 différenciées) */}
          <ChipRow
            chips={BEADS}
            domain="biology"
            dir="ltr"
            gap={SPACING.s}
            delays={[0, STAGGER, STAGGER * 2]}
          />
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S11_FORMULA_META = {
  id: "evolution-biologique-s11-formula",
  durationInFrames: 180,
  component: S11Formula as unknown as React.FC<Record<string, unknown>>,
  description: "Biologie moléculaire — 13 acides aminés (6,0 s, fr, LTR)",
};