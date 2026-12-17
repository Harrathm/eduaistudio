import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS } from "../../theme";

/**
 * S14 — Pénis et scrotum en coupe (diagram fr, LTR, 22,5 s / 675 images).
 *
 * Lecture visuelle (storyboard) : coupe transversale de la verge au centre —
 * deux cylindres pleins orange (corps caverneux) en haut, un cylindre crème
 * ventral (corps spongieux) traversé par un tube navy clair (urètre),
 * enveloppe crème ; inset sagittal du gland recouvert du prépuce. À droite,
 * vignette du scrotum en coupe : peau, muscle dartos, muscle crémaster,
 * testicule et épididyme. Étiquettes à trait fin, ancres orange, aucune ombre.
 * Texte écran : « Pénis : deux corps caverneux + un corps spongieux ».
 *
 * Mouvement : la coupe se dessine en 18 images, étiquettes en stagger 6
 * images, la vignette scrotum entre à 10 s ; zoom 106 % sur l'urètre à la fin ;
 * fade de sortie 8 images. Transitions : fade/fade.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;
const ORANGE60 = COLORS.orange.o60;
const MUTED = COLORS.text.muted;

const BEATS = {
  drawIn: 18,
  scrotumAt: 300, // 10 s
  zoomAt: 540,
  zoomEnd: 640,
  exitFade: 8,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S14Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const envT = fadeIn(frame, 0, BEATS.drawIn);
  const cavT = fadeIn(frame, 2, 16);
  const spongT = fadeIn(frame, 8, 14);
  const urethraT = fadeIn(frame, 14, 10);
  const insetT = fadeIn(frame, 30, 12);
  const scrT = fadeIn(frame, BEATS.scrotumAt, 14);

  const zoom = interpolate(frame, [BEATS.zoomAt, BEATS.zoomEnd], [1, 1.06], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell chapter="Glandes annexes et organes externes" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "92px 64px 28px",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <div
            style={{
              fontFamily: FONTS.heading,
              fontSize: 42,
              fontWeight: 700,
              color: CREAM,
              marginBottom: 12,
              textAlign: "center",
            }}
          >
            Pénis : deux <span style={{ color: ORANGE }}>corps caverneux</span> + un{" "}
            <span style={{ color: ORANGE60 }}>corps spongieux</span>
          </div>

          <div style={{ display: "flex", gap: 60, alignItems: "flex-start" }}>
            {/* Coupe transversale du pénis (+ inset gland/prépuce) — zoom 106 % sur l'urètre en fin */}
            <div
              style={{
                position: "relative",
                width: 1020,
                height: 700,
                flexShrink: 0,
                transform: `scale(${zoom})`,
                transformOrigin: "49% 57%",
              }}
            >
              <svg width="1020" height="700" viewBox="0 0 1020 700" style={{ display: "block", overflow: "visible" }}>
                {/* enveloppe externe (dessin 18 images) */}
                <ellipse
                  cx={500}
                  cy={315}
                  rx={245}
                  ry={240}
                  fill={SURFACE}
                  opacity={0.55}
                  stroke={CREAM}
                  strokeWidth={5}
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * (1 - envT)}
                />
                {/* deux corps caverneux dorsaux */}
                <g opacity={cavT}>
                  <circle cx={412} cy={232} r={92} fill={ORANGE} stroke={CREAM} strokeWidth={4} />
                  <circle cx={588} cy={232} r={92} fill={ORANGE} stroke={CREAM} strokeWidth={4} />
                  <line x1={500} y1={150} x2={500} y2={318} stroke={CREAM} strokeWidth={5} />
                </g>
                {/* corps spongieux ventral */}
                <ellipse cx={500} cy={392} rx={158} ry={112} fill={CREAM} opacity={spongT} />
                {/* urètre : tube navy clair au centre du spongieux */}
                <circle cx={500} cy={398} r={25} fill={MUTED} stroke={DEEP} strokeWidth={4} opacity={urethraT} />

                {/* Inset sagittal : gland recouvert du prépuce */}
                <g opacity={insetT}>
                  <rect x={110} y={572} width={190} height={62} rx={31} fill={SURFACE} stroke={CREAM} strokeWidth={4} />
                  <line x1={120} y1={603} x2={392} y2={603} stroke={MUTED} strokeWidth={6} strokeLinecap="round" />
                  <ellipse cx={335} cy={603} rx={56} ry={50} fill={ORANGE60} stroke={CREAM} strokeWidth={4} />
                  <path d="M272,612 A70,64 0 0 1 396,584" fill="none" stroke={CREAM} strokeWidth={12} strokeLinecap="round" />
                  <circle cx={394} cy={603} r={6} fill={ORANGE} />
                </g>
              </svg>

              <DiagramLabel x={39.2} y={27.9} text="Corps caverneux ×2" side="left" linkLength={60} delay={20} />
              <DiagramLabel x={36.8} y={58.6} text="Corps spongieux" side="left" linkLength={60} delay={26} />
              <DiagramLabel x={51.5} y={56.9} text="Urètre" side="right" linkLength={235} delay={32} />
              <DiagramLabel x={35.8} y={86.1} text="Gland" side="right" linkLength={25} delay={38} />
              <DiagramLabel x={30.9} y={80} text="Prépuce" side="left" linkLength={30} delay={44} />
            </div>

            {/* Vignette scrotum en coupe (entre à 10 s) */}
            <div
              style={{
                position: "relative",
                width: 700,
                height: 700,
                flexShrink: 0,
                opacity: scrT,
                transform: `translateY(${(1 - scrT) * 30}px)`,
              }}
            >
              <svg width="700" height="700" viewBox="0 0 700 700" style={{ display: "block", overflow: "visible" }}>
                <text x={350} y={48} textAnchor="middle" fontFamily={FONTS.heading} fontSize={36} fontWeight={700} fill={CREAM}>
                  Scrotum en coupe
                </text>
                {/* couches pariétales concentriques : peau → dartos → crémaster */}
                <ellipse cx={350} cy={350} rx={235} ry={265} fill={SURFACE} stroke={CREAM} strokeWidth={6} opacity={scrT} />
                <ellipse cx={350} cy={350} rx={208} ry={238} fill="none" stroke={ORANGE60} strokeWidth={9} opacity={scrT} />
                <ellipse
                  cx={350}
                  cy={350}
                  rx={184}
                  ry={214}
                  fill="none"
                  stroke={CREAM}
                  strokeWidth={5}
                  strokeDasharray="12 10"
                  opacity={0.85 * scrT}
                />
                {/* testicule */}
                <ellipse cx={350} cy={405} rx={122} ry={152} fill={ORANGE} stroke={CREAM} strokeWidth={4} opacity={scrT} />
                <g stroke={CREAM} strokeWidth={3.5} fill="none" opacity={0.75 * scrT}>
                  <path d="M290,360 q30,-24 62,-6 q30,16 58,-2" />
                  <path d="M282,415 q34,-26 66,-8 q32,16 64,-4" />
                  <path d="M292,470 q30,-22 60,-6 q28,14 54,-2" />
                </g>
                {/* épididyme : croissant coiffant le testicule */}
                <path
                  d="M238,330 Q350,228 462,330"
                  fill="none"
                  stroke={ORANGE60}
                  strokeWidth={24}
                  strokeLinecap="round"
                  opacity={scrT}
                />
                <path
                  d="M262,322 Q350,246 438,322"
                  fill="none"
                  stroke={CREAM}
                  strokeWidth={4}
                  strokeDasharray="10 8"
                  opacity={0.9 * scrT}
                />
              </svg>

              <DiagramLabel x={21.4} y={30.7} text="Peau" side="left" linkLength={35} delay={312} />
              <DiagramLabel x={22.6} y={45.7} text="Muscle dartos" side="left" linkLength={35} delay={318} />
              <DiagramLabel x={25} y={60.7} text="Muscle crémaster" side="left" linkLength={35} delay={324} />
              <DiagramLabel x={63.6} y={40.7} text="Épididyme" side="right" linkLength={35} delay={330} />
              <DiagramLabel x={65.7} y={64.3} text="Testicule" side="right" linkLength={35} delay={336} />
            </div>
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />
      <Sequence from={durationInFrames - BEATS.exitFade} durationInFrames={BEATS.exitFade} layout="none" name="Sortie — fondu">
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S14_DIAGRAM_META = {
  id: "appareil-reproducteur-homme-s14-diagram",
  durationInFrames: 675,
  component: S14Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Pénis et scrotum en coupe — diagram (22,5 s)",
};
