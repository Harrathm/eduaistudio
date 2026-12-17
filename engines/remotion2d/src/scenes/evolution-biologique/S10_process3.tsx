import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { NodeFlow } from "../../components/NodeFlow";
import { TracePath } from "../../components/TracePath";
import { MicroCamera } from "../../components/MicroCamera";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S10 — Embryologie « divergence et déduction » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Les embryons divergent aux stades avancés ; fentes persistantes chez le poisson,
 *   régressant chez les vertébrés terrestres ; pastilles « poisson le plus primitif »
 *   et « mammifères le plus évolué ».
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle 10 → 46
 *   embryons   : NodeFlow 4 stations aux onsets vocaux (stagger 6)
 *   tracepath  : TracePath divergence poisson ↔ mammifère (60 → 90)
 *   microCam   : push-in ≤ 110 % sur mammifère (80 → 110)
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  embryoStart: 30,
  embryoStagger: STAGGER,
  traceAt: 60,
  traceDur: 30,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Poisson primitif, mammifères évolués";
const domainAccent = COLORS.brand.primary; // Orange 100

const EMBRYOS = [
  { label: "Poisson", x: 180 },
  { label: "Amphibie", x: 420 },
  { label: "Reptile", x: 660 },
  { label: "Mammifère", x: 900 },
] as const;

const DIVERGENCE_D = "M 300 150 C 300 80 600 80 600 150";

export const S10Process3: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Embryologie comparée — divergence"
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

          {/* TracePath : divergence poisson ↔ mammifère */}
          <TracePath
            d={DIVERGENCE_D}
            width={600}
            height={200}
            viewBox="0 0 600 200"
            color={domainAccent}
            strokeWidth={5}
            delay={BEATS.traceAt}
            drawDuration={BEATS.traceDur}
            style={{ position: "absolute", top: 0, left: 0 }}
          />

          {/* MicroCamera push-in ≤ 110 % sur le mammifère */}
          <MicroCamera
            delay={BEATS.embryoStart}
            duration={30}
            zoomTo={1.1}
            style={{
              width: 300,
              height: 200,
              border: `1.5px solid ${COLORS.panel.border}`,
              borderRadius: "12px",
              background: COLORS.bg.deepest,
              position: "absolute",
              top: 200,
              left: 600,
            }}
          >
            <svg width={300} height={200} viewBox="0 0 300 200" style={{ display: "block" }}>
              <ellipse cx={150} cy={100} rx={80} ry={50} fill={COLORS.bg.surface} stroke={domainAccent} strokeWidth={2} />
              <circle cx={120} cy={80} r={12} fill={domainAccent} />
              <circle cx={180} cy={80} r={12} fill={domainAccent} />
            </svg>
          </MicroCamera>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S10_PROCESS3_META = {
  id: "evolution-biologique-s10-process3",
  durationInFrames: 180,
  component: S10Process3 as unknown as React.FC<Record<string, unknown>>,
  description: "Embryologie — divergence et déduction (6,0 s, fr, LTR)",
};