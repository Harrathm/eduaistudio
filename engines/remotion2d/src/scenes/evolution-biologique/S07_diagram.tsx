import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S07 — Cœur des vertébrés « complexification » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Trois cœurs côte à côte (poisson 2 loges, reptile 3 loges cloison
 *   incomplète, oiseau/mammifère 4 loges) ; flèche courbe Orange 100 trace
 *   la progression poisson → mammifère.
 * Chaque loge s'allume avec un nœud Orange 100 numéroté.
 *
 * Note : ComparisonSplit (stub) est binaire (2 panneaux), inadapté à 3
 * cœurs ; remplacé par 3 panneaux dessinés en ligne + flèche courbe
 * dessinée (écart documenté). SmartArrow (stub) ne trace que des droites ;
 * la flèche courbe est un chemin SVG animé en stroke-dashoffset.
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle 10 → 46
 *   loges      : allumage stagger 6 (30 → 84), numérotées
 *   flèche     : tracé courbe 90 → 120
 *   sortie     : fondu 172 → 180
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  chamberStart: 30,
  chamberStagger: STAGGER,
  arrowAt: 90,
  arrowDur: 30,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Cœur : 2 loges poisson, 4 oiseaux/mammifères";
const domainAccent = COLORS.brand.primary; // Orange 100

const W = 960;
const H = 340;

// Chaque cœur : { cx, cy, label, chambres: [{x,y,r,numero}] }
const HEARTS = [
  {
    cx: 300,
    cy: 155,
    label: "Poisson",
    sub: "2 loges",
    chambers: [
      { x: 266, y: 140, r: 14, n: 1 },
      { x: 334, y: 140, r: 14, n: 2 },
    ],
  },
  {
    cx: 480,
    cy: 155,
    label: "Reptile",
    sub: "3 loges",
    chambers: [
      { x: 440, y: 130, r: 13, n: 1 },
      { x: 520, y: 130, r: 13, n: 2 },
      { x: 480, y: 175, r: 16, n: 3 },
    ],
  },
  {
    cx: 660,
    cy: 155,
    label: "Oiseau /\nMammifère",
    sub: "4 loges",
    chambers: [
      { x: 622, y: 130, r: 13, n: 1 },
      { x: 698, y: 130, r: 13, n: 2 },
      { x: 622, y: 175, r: 15, n: 3 },
      { x: 698, y: 175, r: 15, n: 4 },
    ],
  },
] as const;

// Flèche courbe poisson → mammifère
const ARROW_D = "M 355 155 Q 485 105 615 155";
const ARROW_LEN = 330;

const Chamber: React.FC<{
  x: number;
  y: number;
  r: number;
  n: number;
  startAt: number;
}> = ({ x, y, r, n, startAt }) => {
  const frame = useCurrentFrame();
  const lit = interpolate(frame - startAt, [0, DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <g>
      <circle
        cx={x}
        cy={y}
        r={r}
        fill={COLORS.bg.surface}
        stroke={alpha(COLORS.text.primary, 0.35)}
        strokeWidth="1.5"
      />
      <circle
        cx={x}
        cy={y}
        r={r}
        fill={domainAccent}
        opacity={lit}
      />
      <text
        x={x}
        y={y + 5}
        textAnchor="middle"
        fill={lit > 0.5 ? COLORS.text.onBrand : COLORS.text.muted}
        fontSize={11}
        fontWeight={800}
        fontFamily={FONTS.body}
        pointerEvents="none"
      >
        {n}
      </text>
    </g>
  );
};

export const S07Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const arrowDraw = interpolate(frame - BEATS.arrowAt, [0, BEATS.arrowDur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const arrowOffset = interpolate(arrowDraw, [0, 1], [ARROW_LEN, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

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

          {/* Diagramme unique : 3 cœurs + flèche courbe */}
          <div style={{ width: W, height: H + 60, position: "relative" }}>
            <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ display: "block" }}>
              {/* Cœurs et chambres */}
              {HEARTS.map((heart, h) => (
                <g key={h}>
                  {/* Septum incomplet reptile (entre loges 1 et 2) */}
                  {h === 1 && (
                    <line
                      x1={440}
                      y1={130}
                      x2={520}
                      y2={130}
                      stroke={alpha(COLORS.text.primary, 0.4)}
                      strokeWidth="1.5"
                      strokeDasharray="6 4"
                      strokeLinecap="round"
                    />
                  )}
                  {heart.chambers.map((c, ci) => {
                    const startAt =
                      BEATS.chamberStart +
                      (h * heart.chambers.length + ci) * BEATS.chamberStagger;
                    return (
                      <Chamber key={c.n} x={c.x} y={c.y} r={c.r} n={c.n} startAt={startAt} />
                    );
                  })}
                </g>
              ))}
              {/* Labels sous chaque cœur */}
              {HEARTS.map((heart, h) => {
                const lines = heart.label.split(/\n/);
                return (
                  <g key={h}>
                    {lines.map((ln, i) => (
                      <text
                        key={i}
                        x={heart.cx}
                        y={200 + i * 16}
                        textAnchor="middle"
                        fill={COLORS.text.secondary}
                        fontSize={13}
                        fontFamily={FONTS.body}
                      >
                        {ln}
                      </text>
                    ))}
                    <text
                      x={heart.cx}
                      y={200 + lines.length * 16}
                      textAnchor="middle"
                      fill={COLORS.text.muted}
                      fontSize={11}
                      fontFamily={FONTS.body}
                    >
                      {heart.sub}
                    </text>
                  </g>
                );
              })}
            </svg>

            {/* Flèche courbe poisson → mammifère (au-dessus des cœurs) */}
            <svg
              width={W}
              height={H}
              viewBox={`0 0 ${W} ${H}`}
              style={{ position: "absolute", top: 0, left: 0, display: "block", pointerEvents: "none" }}
            >
              <path
                d={ARROW_D}
                fill="none"
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeDasharray={`${ARROW_LEN} ${ARROW_LEN}`}
                strokeDashoffset={arrowOffset}
              />
              <path
                d="M 615 155 L 600 147 M 615 155 L 600 163"
                stroke={domainAccent}
                strokeWidth="5"
                strokeLinecap="round"
              />
            </svg>
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S07_DIAGRAM_META = {
  id: "evolution-biologique-s07-diagram2",
  durationInFrames: 180,
  component: S07Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Cœur des vertébrés — complexification (6,0 s, fr, LTR)",
};
