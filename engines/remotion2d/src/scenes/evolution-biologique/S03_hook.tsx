import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { DiagramLabel } from "../../components/DiagramLabel";
import { SmartArrow } from "../../components/SmartArrow";
import { MicroCamera } from "../../components/MicroCamera";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, STAGGER, TEXT_SIZES, alpha, domainColor } from "../../theme";

/**
 * S03 — Chiffre clé « membre antérieur » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Quatre squelettes de membre antérieur (homme, chat, oiseau, baleine)
 *   alignés ; les os H, R, C, M, P s'allument en même couleur (plan commun)
 *   à chaque espèce ; pastille Orange 100 avec chiffre clé.
 * DiagramLabel par étiquette à filet ; MicroCamera zoom ≤ 110 % sur chaque
 * membre à son tour. Aucun halo, easing unique ease-out-expo.
 *
 * Animation (images, theme.ts) :
 *   titre        : cascade 10 → 40
 *   os H,R,C,M,P : allumage staggered 30 → 54 (écart 6, tous les membres)
 *   microCamera  : zoom 60 → 90 sur le membre humain (1er)
 *   label        : DiagramLabel 95 → 115
 *   chiffre clé  : pastille 120 → 130
 *   sortie       : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  boneStart: 30,
  boneStagger: STAGGER,
  cameraAt: 60,
  cameraDuration: 30,
  labelAt: 95,
  keyAt: 120,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Membre antérieur : même plan, fonctions différentes";
const LIMBS = ["Homme", "Chat", "Baleine"] as const; // 3 espèces = voix S03 (correction revue 16/12)
const BONES = ["H", "R", "C", "M", "P"] as const;

// Géométrie des 4 membres (viewBox 960×300). Une colonne par espèce.
const LIMB_X = [180, 480, 780];
const SEGMENT_Y = [60, 110, 160, 210, 260];
const SEGMENT_W = 44;
const SEGMENT_H = 26;
const GAP = 8;

const domainAccent = COLORS.brand.primary; // Orange 100

/** Un membre antérieur : 5 segments verticaux qui s'allument les uns après les autres. */
const LimbChain: React.FC<{
  /** Index de l'espèce (0..3) → position X */
  index: number;
  /** Délai de départ de l'allumage du premier os (images) */
  startAt: number;
}> = ({ index, startAt }) => {
  const frame = useCurrentFrame();
  const cx = LIMB_X[index];
  const accent = domainAccent;

  return (
    <g>
      {/* Segments osseux (base navy 85, allumage Orange 100) */}
      {BONES.map((bone, bi) => {
        const at = startAt + bi * BEATS.boneStagger;
        const lit = interpolate(frame - at, [0, DUR.micro], [0, 1], {
          easing: EASING,
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const sx = cx - SEGMENT_W / 2;
        const sy = SEGMENT_Y[bi];
        return (
          <g key={bone}>
            {/* Segment éteint (fond) */}
            <rect
              x={sx}
              y={sy}
              width={SEGMENT_W}
              height={SEGMENT_H}
              rx={RADIUS.s}
              fill={COLORS.bg.surface}
              stroke={alpha(COLORS.text.primary, 0.35)}
              strokeWidth="1"
            />
            {/* Segment allumé (Orange 100) */}
            <rect
              x={sx}
              y={sy}
              width={SEGMENT_W}
              height={SEGMENT_H}
              rx={RADIUS.s}
              fill={accent}
              opacity={lit}
            />
            {/* Lettre de l'os */}
            <text
              x={sx + SEGMENT_W / 2}
              y={sy + SEGMENT_H / 2 + 5}
              textAnchor="middle"
              fill={lit > 0.5 ? COLORS.text.onBrand : COLORS.text.muted}
              fontSize={14}
              fontWeight={700}
              fontFamily={FONTS.body}
              pointerEvents="none"
            >
              {bone}
            </text>
          </g>
        );
      })}
      {/* Connexion entre segments (trait fin) */}
      {BONES.slice(0, -1).map((_, bi) => (
        <line
          key={bi}
          x1={cx}
          y1={SEGMENT_Y[bi] + SEGMENT_H}
          x2={cx}
          y2={SEGMENT_Y[bi + 1]}
          stroke={alpha(COLORS.text.primary, 0.25)}
          strokeWidth="1"
          strokeLinecap="round"
        />
      ))}
      {/* Nom de l'espèce sous le membre */}
      <text
        x={cx}
        y={292}
        textAnchor="middle"
        fill={COLORS.text.secondary}
        fontSize={13}
        fontFamily={FONTS.body}
      >
        {LIMBS[index]}
      </text>
    </g>
  );
};

export const S03Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter={null}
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

          {/* Quatre membres antérieurs sous loupe MicroCamera (zoom ≤ 110 %) */}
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

          {/* Étiquette os homologue sur le premier membre (os H) */}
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

          {/* Chiffre clé — 4 membres comparés */}
          <div
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: SPACING.s,
              padding: `${SPACING.s}px ${SPACING.l}px`,
              background: domainAccent,
              borderRadius: RADIUS.pill,
              color: COLORS.text.onBrand,
              fontFamily: FONTS.heading,
              fontSize: TEXT_SIZES.label,
              fontWeight: 800,
              opacity: interpolate(frame - BEATS.keyAt, [0, DUR.micro], [0, 1], {
                easing: EASING,
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
              }),
              transform: `scale(${interpolate(frame - BEATS.keyAt, [0, DUR.micro], [0.6, 1])})`,
            }}
          >
            <span style={{ width: 10, height: 10, borderRadius: "50%", background: COLORS.text.onBrand }} />
            3 membres — 1 plan
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S03_HOOK_META = {
  id: "evolution-biologique-s03-hook2",
  durationInFrames: 180,
  component: S03Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Chiffre clé — membre antérieur (6,0 s, fr, LTR)",
};
