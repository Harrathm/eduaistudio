import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { LowerThird } from "../../components/LowerThird";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S04 — Définition « évolution biologique » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Un tronc unique se divise en branches représentant les espèces actuelles ;
 *   le mot « ancêtre commun » s'ancre avec une pastille Orange 100 ;
 *   lower third Navy 85 à filet orange.
 *   KineticTitle construit le texte mot à mot. ease-out-expo, pas de rebond.
 *
 * Note : NodeFlow (stub) est une rangée horizontale, inadaptée à un arbre
 * bifurqué ; remplacé par un arbre dessiné en ligne (SVG) qui exprime la
 * divergence à partir d'un ancêtre unique.
 *
 * Animation (images, theme.ts) :
 *   titre      : cascade KineticTitle 10 → 58 (écart 6)
 *   tronc      : tracé 20 → 40
 *   racine     : pastille Orange 100 « ancêtre commun » 40 → 50
 *   branches   : tracé 60 → 95
 *   extrémités : espèces apparaissent 95 → 115
 *   lowerThird : 120 → 130
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  trunkAt: 20,
  trunkDur: 20,
  rootAt: 40,
  rootDur: 10,
  branchesAt: 60,
  branchesDur: 35,
  leavesAt: 95,
  leavesDur: 20,
  lowerThirdAt: 120,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Toutes les espèces : une seule espèce ancestrale.";
const domainAccent = COLORS.brand.primary; // Orange 100

// Longueurs des segments de l'arbre (pour stroke-dashoffset)
const TRUNK_LEN = 100;
const BRANCH_LEN = 150;

export const S04Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // Tracé du tronc (ease-out-expo)
  const trunkDraw = interpolate(frame - BEATS.trunkAt, [0, BEATS.trunkDur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const trunkOffset = interpolate(trunkDraw, [0, 1], [TRUNK_LEN, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Pastille racine (Orange 100)
  const rootP = interpolate(frame - BEATS.rootAt, [0, BEATS.rootDur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Tracé des 3 branches
  const branchDraw = interpolate(frame - BEATS.branchesAt, [0, BEATS.branchesDur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const branchOffset = interpolate(branchDraw, [0, 1], [BRANCH_LEN, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Apparition des espèces (extrémités)
  const leafP = interpolate(frame - BEATS.leavesAt, [0, BEATS.leavesDur], [0, 1], {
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
          {/* Titre définition — KineticTitle en cascade */}
          <KineticTitle
            title={TITLE}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* Arbre bifurqué : tronc unique → branches → espèces */}
          <div
            style={{
              width: 620,
              height: 300,
              position: "relative",
            }}
          >
            <svg width="620" height="300" viewBox="0 0 620 300" style={{ display: "block" }}>
              {/* Tronc */}
              <line
                x1={310}
                y1={250}
                x2={310}
                y2={150}
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
                fill="none"
                strokeDasharray={`${TRUNK_LEN} ${TRUNK_LEN}`}
                strokeDashoffset={trunkOffset}
              />
              {/* Branches */}
              <line
                x1={310}
                y1={150}
                x2={180}
                y2={70}
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
                fill="none"
                strokeDasharray={`${BRANCH_LEN} ${BRANCH_LEN}`}
                strokeDashoffset={branchOffset}
              />
              <line
                x1={310}
                y1={150}
                x2={310}
                y2={70}
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
                fill="none"
                strokeDasharray={`${BRANCH_LEN} ${BRANCH_LEN}`}
                strokeDashoffset={branchOffset}
              />
              <line
                x1={310}
                y1={150}
                x2={440}
                y2={70}
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
                fill="none"
                strokeDasharray={`${BRANCH_LEN} ${BRANCH_LEN}`}
                strokeDashoffset={branchOffset}
              />
              {/* Racine : pastille Orange 100 « ancêtre commun » */}
              <circle
                cx={310}
                cy={250}
                r={14}
                fill={domainAccent}
                opacity={rootP}
                style={{ transform: `scale(${interpolate(rootP, [0, 1], [0.4, 1])})`, transformOrigin: "center" }}
              />
              <text
                x={310}
                y={272}
                textAnchor="middle"
                fill={COLORS.text.primary}
                fontSize={15}
                fontWeight={800}
                fontFamily={FONTS.heading}
                opacity={rootP}
              >
                ancêtre commun
              </text>
              {/* Espèces aux extrémités des branches */}
              {["Humain", "Chat", "Baleine"].map((name, i) => {
                const x = [180, 310, 440][i];
                return (
                  <g key={name}>
                    <circle
                      cx={x}
                      cy={70}
                      r={9}
                      fill={COLORS.bg.surface}
                      stroke={domainAccent}
                      strokeWidth="2"
                      opacity={leafP}
                    />
                    <text
                      x={x}
                      y={90}
                      textAnchor="middle"
                      fill={COLORS.text.secondary}
                      fontSize={13}
                      fontFamily={FONTS.body}
                      opacity={leafP}
                    >
                      {name}
                    </text>
                  </g>
                );
              })}
            </svg>
          </div>

          {/* Lower third — terme du chapitre */}
          <LowerThird
            title="Définition — évolution biologique"
            subtitle="Théorie de l'évolution biologique"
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

export const S04_CONCEPT_META = {
  id: "evolution-biologique-s04-concept",
  durationInFrames: 180,
  component: S04Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Définition — évolution biologique (6,0 s, fr, LTR)",
};
