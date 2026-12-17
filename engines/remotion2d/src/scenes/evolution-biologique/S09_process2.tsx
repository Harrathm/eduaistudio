import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { NodeFlow } from "../../components/NodeFlow";
import { InsetVignette } from "../../components/InsetVignette";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S09 — Embryologie « stade précoce » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Quatre embryons de vertébrés quasi identiques au stade 1 ;
 *   fentes branchiales et queue mises en évidence par pastilles Orange 100 ;
 *   InsetVignette pour le détail embryonnaire.
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle 10 → 46
 *   embryons   : NodeFlow 4 stations activées aux onsets vocaux (stagger 6)
 *   vignette   : InsetVignette détail fentes branchiales (70 → 90)
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  embryoStart: 30,
  embryoStagger: STAGGER,
  vignetteAt: 70,
  vignetteDur: 20,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Embryons précoces : fentes branchiales et queue";
const domainAccent = COLORS.brand.primary; // Orange 100

const EMBRYOS = [
  { label: "Poisson", x: 180 },
  { label: "Amphibie", x: 420 },
  { label: "Reptile", x: 660 },
  { label: "Mammifère", x: 900 },
] as const;

export const S09Embryologie: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Embryologie comparée"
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
          <KineticTitle
            title={TITLE}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* NodeFlow : 4 embryons activés aux mots de la voix */}

          <NodeFlow
            steps={EMBRYOS.map((e) => ({ label: e.label }))}
            domain="biology"
            dir="ltr"
            delay={BEATS.embryoStart}
            delays={[BEATS.embryoStart, BEATS.embryoStart + STAGGER, BEATS.embryoStart + STAGGER * 2, BEATS.embryoStart + STAGGER * 3]}
            nodeSize={80}
            style={{ color: domainAccent }}
          />

          {/* InsetVignette détail fentes branchiales */}
          <InsetVignette
            delay={BEATS.vignetteAt}
            duration={BEATS.vignetteDur}
            radius={120}
            blur={15}
            style={{
              position: "absolute",
              top: 200,
              left: 400,
            }}
          >
            <div style={{ color: COLORS.text.primary, fontSize: TEXT_SIZES.label }}>
              Fentes branchiales : structure pharyngée
            </div>
          </InsetVignette>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S09_EMBRYOLOGIE_STADE_PRECOCE_META = {
  id: "evolution-biologique-s09-process2",
  durationInFrames: 180,
  component: S09Embryologie as unknown as React.FC<Record<string, unknown>>,
  description: "Embryologie — stade précoce (6,0 s, fr, LTR)",
};