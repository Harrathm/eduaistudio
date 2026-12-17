import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { TracePath } from "../../components/TracePath";
import { MicroCamera } from "../../components/MicroCamera";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S13 — Principe « plus d'écart = ancêtre plus éloigné » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Texte cinétique mot à mot : « Plus les séquences diffèrent, plus l'ancêtre commun est éloigné dans le temps. »
   TracePath : axe du temps allongé avecPastille Orange sur le mot-clé « ancêtre ».
   MicroCamera : zoom ≤ 110 % sur le chiffre clé « éloigné ».
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle mot à mot, stagger 6
 *   tracepath  : TracePath avec délai d'apparition
 *   microcam   : MicroCamera zoom sur le mot « éloigné »
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 0,
  tracePathAt: 30,
  microAt: 60,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Plus d'écart = ancêtre plus éloigné";
const domainAccent = COLORS.brand.primary; // Orange 100

export const S13Process: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Principe phylogénétique"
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
          {/* Titre cinétique mot à mot */}
          <KineticTitle
            title={TITLE}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* TracePath : axe du temps avec pastille sur le mot clé */}
          <TracePath
            d="M 50 150 L 550 150"
            width={600}
            height={200}
            viewBox="0 0 600 200"
            color={domainAccent}
            strokeWidth={5}
            delay={BEATS.tracePathAt}
            drawDuration={90}
            style={{ position: "absolute", top: 0, left: 0 }}
          />

          {/* MicroCamera : zoom sur le mot-clé "éloigné" */}
          <MicroCamera
            zoomFrom={1}
            zoomTo={1.1}
            delay={BEATS.microAt}
            duration={30}
            style={{ width: 200, height: 120 }}
          >
            <div style={{ color: COLORS.text.primary, fontSize: 24, textAlign: "center" }}>
              ×1.1
            </div>
          </MicroCamera>

        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S13_PROCESS_META = {
  id: "evolution-biologique-s13-process4",
  durationInFrames: 180,
  component: S13Process as unknown as React.FC<Record<string, unknown>>,
  description: "Principe — ancêtre plus éloigné (6,0 s, fr, LTR)",
};