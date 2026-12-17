import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { DiagramLabel } from "../../components/DiagramLabel";
import { MicroCamera } from "../../components/MicroCamera";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S06 — Membre antérieur « organes homologues » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Quatre squelettes de membre antérieur superposés ; mêmes os H, R, C, M, P
 *   en couleur identique, proportions et fonctions différentes selon l'espèce ;
 *   pastille Orange 100 sur chaque os homologue.
 * DiagramLabel avec étiquettes à filet (ancre Orange 100, texte Crème) ;
 * os homologues s'allument en stagger 6 ; MicroCamera ≤ 110 %.
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle 10 → 46
 *   os H..P    : allumage stagger 6 (30 → 54) sur les 4 membres
 *   microCamera: zoom 60 → 90 sur le membre humain
 *   label      : DiagramLabel 95 → 115
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  boneStart: 30,
  boneStagger: STAGGER,
  cameraAt: 60,
  cameraDuration: 30,
  labelAt: 95,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "H, R, C, M, P — même plan osseux";
const domainAccent = COLORS.brand.primary; // Orange 100

const LIMBS = ["Homme", "Chat", "Oiseau", "Baleine"] as const;
const LIMB_X = [180, 400, 620, 840];
// Hauteurs de segment par espèce (proportions différentes) — os H, R, C, M, P
const SEG_H = {
  Homme: [26, 26, 14, 14, 12],
  Chat: [24, 28, 12, 16, 10],
  Oiseau: [20, 30, 8, 12, 8],
  Baleine: [30, 20, 10, 8, 6],
};
const SEGMENT_W = 44;
const SEGMENT_Y_START = 60;
const GAP = 10;

const LimbChain: React.FC<{
  index: number;
  startAt: number;
}> = ({ index, startAt }) => {
  const frame = useCurrentFrame();
  const cx = LIMB_X[index];
  const name = LIMBS[index];
  const heights = SEG_H[name];
  const accent = domainAccent;

  // Calcul des positions Y cumulées
  let y = SEGMENT_Y_START;
  const segs = heights.map((h) => {
    const s = { x: cx - SEGMENT_W / 2, y, w: SEGMENT_W, h };
    y += h + GAP;
    return s;
  });

  return (
    <g>
      {segs.map((s, bi) => {
        const at = startAt + bi * BEATS.boneStagger;
        const lit = interpolate(frame - at, [0, DUR.micro], [0, 1], {
          easing: EASING,
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const bone = ["H", "R", "C", "M", "P"][bi];
        return (
          <g key={bone}>
            <rect
              x={s.x}
              y={s.y}
              width={s.w}
              height={s.h}
              rx={RADIUS.s}
              fill={COLORS.bg.surface}
              stroke={alpha(COLORS.text.primary, 0.35)}
              strokeWidth="1"
            />
            <rect
              x={s.x}
              y={s.y}
              width={s.w}
              height={s.h}
              rx={RADIUS.s}
              fill={accent}
              opacity={lit}
            />
            <text
              x={s.x + s.w / 2}
              y={s.y + s.h / 2 + 5}
              textAnchor="middle"
              fill={lit > 0.5 ? COLORS.text.onBrand : COLORS.text.muted}
              fontSize={12}
              fontWeight={700}
              fontFamily={FONTS.body}
              pointerEvents="none"
            >
              {bone}
            </text>
          </g>
        );
      })}
      {segs.slice(0, -1).map((s, bi) => (
        <line
          key={bi}
          x1={cx}
          y1={s.y + s.h}
          x2={cx}
          y2={segs[bi + 1].y}
          stroke={alpha(COLORS.text.primary, 0.25)}
          strokeWidth="1"
          strokeLinecap="round"
        />
      ))}
      <text
        x={cx}
        y={SEGMENT_Y_START + heights.reduce((a, b) => a + b, 0) + (heights.length - 1) * GAP + 16}
        textAnchor="middle"
        fill={COLORS.text.secondary}
        fontSize={12}
        fontFamily={FONTS.body}
      >
        {name}
      </text>
    </g>
  );
};

export const S06Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Anatomie comparée"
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

          {/* Quatre membres avec proportions d'espèce, sous loupe MicroCamera */}
          <MicroCamera
            delay={BEATS.cameraAt}
            duration={BEATS.cameraDuration}
            zoomTo={1.1}
            style={{
              width: 960,
              height: 300,
              border: `1.5px solid ${COLORS.panel.border}`,
              borderRadius: RADIUS.l,
              background: COLORS.bg.deepest,
            }}
          >
            <svg width="960" height="300" viewBox="0 0 960 300" style={{ display: "block" }}>
              {LIMBS.map((_, i) => (
                <LimbChain key={i} index={i} startAt={BEATS.boneStart} />
              ))}
            </svg>
          </MicroCamera>

          {/* Étiquettes organe homologue sur le premier membre (os H) */}
          <DiagramLabel
            x={18.75}
            y={20}
            text="Os homologue"
            term="Humerus"
            side="right"
            linkLength={120}
            domain="biology"
            delay={BEATS.labelAt}
          />
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S06_DIAGRAM_META = {
  id: "evolution-biologique-s06-diagram",
  durationInFrames: 180,
  component: S06Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Membre antérieur — organes homologues (6,0 s, fr, LTR)",
};
