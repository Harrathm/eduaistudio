import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { EndCard } from "../../components/EndCard";
import { KineticTitle } from "../../components/KineticTitle";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S18 — Conclusion « message de clôture » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Navy 100 sobre ; logo blanc complet EDUAI Learning + rappel chapitre/niveau ;
 *   message de clôture centré en blanc Cormorant Garamond.
 *
 * Animation (images, theme.ts) :
 *   EndCard avec logo ; KineticTitle apparaît ; fondu propre vers la carte CTA.
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 12,
  exitAt: 138,
  exitFade: DUR.micro,
} as const;

const TITLE = "Conclusion — message de clôture";
const domainAccent = COLORS.brand.primary; // Orange 100

export const S18Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Conclusion"
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
        texture={
          <HexLattice
            maxOpacity={0.08}
            fadeInAt={0}
            fadeInFrames={DUR.micro}
            fadeOutAt={120}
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
          {/* KineticTitle : message de clôture */}
          <KineticTitle
            title="C'est la fin du cours"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* EndCard : logo + chapitre/niveau */}
          <EndCard
            lessonTitle="Évolution biologique"
            nextLesson="Prochaine séquence"
            dir="ltr"
          />

        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S18_OUTRO_META = {
  id: "evolution-biologique-s18-outro",
  durationInFrames: 150,
  component: S18Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Conclusion — message de clôture (5,0 s, fr, LTR)",
};