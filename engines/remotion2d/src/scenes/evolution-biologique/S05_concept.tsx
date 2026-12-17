import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { TracePath } from "../../components/TracePath";
import { LowerThird } from "../../components/LowerThird";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S05 — Définition « phylogénie » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Arbre phylogénétique schématique : nœuds de parenté et branches ;
 *   le titre « phylogénie » s'affiche en blanc 72 px avec filet Orange 100 ;
 *   lower third persistant.
 * TracePath dessine les branches ; KineticTitle construit le titre mot à mot.
 *
 * Animation (images, theme.ts) :
 *   titre        : cascade KineticTitle 10 → 46
 *   tronc        : TracePath 30 → 60
 *   branches     : TracePath 60 → 90 (3 branches, stagger 6)
 *   nœuds        : cercles Orange 100 apparaissent aux joints 75 → 105
 *   lowerThird   : 110 → 120
 *   sortie       : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  trunkAt: 30,
  trunkDur: 30,
  branchAt: 60,
  branchDur: 30,
  nodeAt: 75,
  nodeDur: 10,
  lowerThirdAt: 110,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Phylogénie : liens de parenté entre espèces";
const domainAccent = COLORS.brand.primary; // Orange 100

const VIEW = "0 0 600 300";
const W = 600;
const H = 300;

// Segments de l'arbre : { d, delay }
const SEGMENTS = [
  { d: "M 300 260 L 300 150", delay: BEATS.trunkAt, dur: BEATS.trunkAt + BEATS.trunkDur - BEATS.trunkAt },
  { d: "M 300 150 L 120 60", delay: BEATS.branchAt, dur: BEATS.branchDur },
  { d: "M 300 150 L 300 60", delay: BEATS.branchAt + STAGGER, dur: BEATS.branchDur },
  { d: "M 300 150 L 480 60", delay: BEATS.branchAt + STAGGER * 2, dur: BEATS.branchDur },
] as const;

// Nœuds (x, y, label)
const NODES = [
  { x: 300, y: 260, label: "Racine" },
  { x: 300, y: 150, label: "Parenté" },
  { x: 120, y: 60, label: "Espèce A" },
  { x: 300, y: 60, label: "Espèce B" },
  { x: 480, y: 60, label: "Espèce C" },
] as const;

export const S05Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // Apparition des nœuds (Orange 100) après leur branche parente
  const nodeP = (baseDelay: number) =>
    interpolate(frame - baseDelay, [0, BEATS.nodeDur], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Définition et phylogénie"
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
            opacity: 0.05,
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
          {/* Titre — KineticTitle en cascade */}
          <KineticTitle
            title={TITLE}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* Arbre phylogénétique — TracePath dessine les branches */}
          <div
            style={{
              position: "relative",
              width: W,
              height: H,
              marginTop: 20,
            }}
          >
            {SEGMENTS.map((seg, i) => (
              <TracePath
                key={i}
                d={seg.d}
                width={W}
                height={H}
                viewBox={VIEW}
                color={domainAccent}
                strokeWidth={5}
                delay={seg.delay}
                drawDuration={seg.dur}
                style={{ position: "absolute", top: 0, left: 0 }}
              />
            ))}
            {/* Nœuds de parenté (Orange 100) */}
            {NODES.map((node, i) => {
              const base = [BEATS.trunkAt, BEATS.trunkAt + BEATS.trunkDur, BEATS.branchAt + BEATS.branchDur, BEATS.branchAt + STAGGER + BEATS.branchDur, BEATS.branchAt + STAGGER * 2 + BEATS.branchDur][i];
              const p = nodeP(base);
              return (
                <svg
                  key={i}
                  width={W}
                  height={H}
                  viewBox={VIEW}
                  style={{ position: "absolute", top: 0, left: 0, display: "block" }}
                >
                  <circle
                    cx={node.x}
                    cy={node.y}
                    r={i < 2 ? 11 : 8}
                    fill={domainAccent}
                    opacity={p}
                    style={{ transform: `scale(${interpolate(p, [0, 1], [0.3, 1])})`, transformOrigin: "center" }}
                  />
                </svg>
              );
            })}
          </div>

          {/* Lower third — terme du chapitre */}
          <LowerThird
            title="Définition — phylogénie"
            subtitle="Liens de parenté entre espèces"
            domain="biology"
            side="left"
            delay={BEATS.lowerThirdAt}
          />
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S05_CONCEPT_META = {
  id: "evolution-biologique-s05-concept2",
  durationInFrames: 180,
  component: S05Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Définition — phylogénie (6,0 s, fr, LTR)",
};
