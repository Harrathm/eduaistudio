import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S09 — Position scrotale et température (concept fr, LTR, 22,5 s / 675 images).
 *
 * Lecture visuelle (storyboard) : deux thermomètres côte à côte — à gauche,
 * dans le scrotum, légende « ≈ 35 °C », colonne orange ; à droite, dans un
 * buste schématique navy, légende « température centrale ». Entre les deux,
 * une bande crème « 2 à 3 °C de moins ». Sous le thermomètre scrotal, pastille
 * orange « spermatogenèse possible » ; au-dessus du thermomètre central,
 * pastille navy barrée d'un trait crème « spermatogenèse bloquée ». Deux
 * pictogrammes de muscles (dartos, crémaster) à flèches verticales opposées.
 *
 * Mouvement : les deux colonnes montent en 14 images ; la bande d'écart
 * apparaît à 5 s ; les pastilles en stagger 6 à 9 s ; les flèches musculaires
 * font une seule oscillation puis se figent (aucun rebond) ; coupe interne à
 * 16 s sur les muscles. Transitions : fade/fade.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;

const BEATS = {
  colScrotal: 0,
  colCentral: 6, // stagger 6 — les deux colonnes montent en 14 images
  colDraw: 14,
  bandeAt: 150, // 5 s
  pastillesAt: 270, // 9 s
  musclesAt: 480, // coupe interne 16 s
  musclesIn: 14,
  exitFade: 8,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** Thermomètre SVG : colonne qui monte en 14 images, base commune (y=352). */
const Thermometer: React.FC<{ t: number; color: string; maxH: number }> = ({ t, color, maxH }) => {
  const h = maxH * t;
  return (
    <svg width="120" height="410" viewBox="0 0 120 410">
      <rect x={38} y={28} width={44} height={324} rx={22} fill={COLORS.panel.fill} stroke={CREAM} strokeWidth={4} />
      <rect x={50} y={352 - h} width={20} height={h} rx={10} fill={color} />
      <circle cx={60} cy={362} r={34} fill={color} stroke={CREAM} strokeWidth={4} />
      {[80, 140, 200, 260].map((y) => (
        <line key={y} x1={84} y1={y} x2={100} y2={y} stroke={CREAM} strokeWidth={3} strokeLinecap="round" opacity={0.7} />
      ))}
    </svg>
  );
};

/** Pictogramme dartos : poche scrotale plissée (trait crème). */
const DartosGlyph: React.FC = () => (
  <svg width="72" height="72" viewBox="0 0 64 64" aria-hidden>
    <path d="M15,9 C9,25 12,44 23,54 C29,59 37,58 43,52 C53,42 56,24 49,9" fill="none" stroke={CREAM} strokeWidth={4} strokeLinecap="round" />
    <path d="M18,24 C26,20 38,20 46,24 M20,37 C28,33 38,33 44,37" fill="none" stroke={CREAM} strokeWidth={3.5} strokeLinecap="round" />
  </svg>
);

/** Pictogramme crémaster : cordon qui entoure le testicule (trait crème). */
const CremasterGlyph: React.FC = () => (
  <svg width="72" height="72" viewBox="0 0 64 64" aria-hidden>
    <ellipse cx={30} cy={40} rx={16} ry={20} fill="none" stroke={CREAM} strokeWidth={4} />
    <path d="M30,20 C30,9 39,5 47,9 C54,12 54,21 47,23" fill="none" stroke={CREAM} strokeWidth={4} strokeLinecap="round" />
  </svg>
);

export const S09Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const colScrotalT = fadeIn(frame, BEATS.colScrotal, BEATS.colDraw);
  const colCentralT = fadeIn(frame, BEATS.colCentral, BEATS.colDraw);
  const bandeT = fadeIn(frame, BEATS.bandeAt, 14);
  const pastPossibleT = fadeIn(frame, BEATS.pastillesAt, BEATS.musclesIn);
  const pastBloqueeT = fadeIn(frame, BEATS.pastillesAt + 6, BEATS.musclesIn);
  const musclesT = fadeIn(frame, BEATS.musclesAt, BEATS.musclesIn);

  // Une seule oscillation verticale des flèches musculaires, puis figées (aucun rebond)
  const osc = interpolate(frame, [BEATS.musclesAt + 14, BEATS.musclesAt + 30, BEATS.musclesAt + 46], [0, -12, 0], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell chapter="Le testicule : de l'organe au tubule" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "100px 64px 36px",
            display: "flex",
            flexDirection: "column",
            gap: 18,
          }}
        >
          <div style={{ display: "flex", alignItems: "flex-start", justifyContent: "center", gap: 40 }}>
            {/* Zone scrotale (gauche) */}
            <div style={{ width: 520, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
              <span
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.chip,
                  fontWeight: 700,
                  color: DEEP,
                  background: ORANGE,
                  borderRadius: 999,
                  padding: "8px 26px",
                }}
              >
                Scrotum
              </span>
              <div style={{ position: "relative", width: 360, height: 430, display: "flex", justifyContent: "center" }}>
                {/* Silhouette scrotale stylisée derrière le thermomètre */}
                <div
                  style={{
                    position: "absolute",
                    bottom: 6,
                    width: 300,
                    height: 330,
                    borderRadius: "50% 50% 46% 46%",
                    border: `4px solid ${ORANGE}`,
                    background: `${ORANGE}14`,
                  }}
                />
                <div style={{ position: "relative", paddingTop: 8 }}>
                  <Thermometer t={colScrotalT} color={ORANGE} maxH={238} />
                </div>
              </div>
              <span style={{ fontFamily: FONTS.heading, fontSize: 48, fontWeight: 800, color: ORANGE }}>≈ 35 °C</span>
              <div
                style={{
                  background: ORANGE,
                  borderRadius: 999,
                  padding: "12px 30px",
                  opacity: pastPossibleT,
                  transform: `translateY(${(1 - pastPossibleT) * 16}px)`,
                }}
              >
                <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 700, color: DEEP }}>
                  spermatogenèse possible
                </span>
              </div>
            </div>

            {/* Bande d'écart centrale (5 s) */}
            <div
              style={{
                alignSelf: "center",
                marginTop: 120,
                background: CREAM,
                borderRadius: 16,
                padding: "20px 30px",
                textAlign: "center",
                opacity: bandeT,
                transform: `scale(${0.85 + 0.15 * bandeT})`,
                maxWidth: 330,
              }}
            >
              <span style={{ fontFamily: FONTS.heading, fontSize: 40, fontWeight: 800, color: DEEP, lineHeight: 1.15 }}>
                2 à 3 °C
                <br />
                de moins
              </span>
            </div>

            {/* Zone centrale / buste (droite) */}
            <div style={{ width: 520, display: "flex", flexDirection: "column", alignItems: "center", gap: 14 }}>
              <div
                style={{
                  background: DEEP,
                  border: `2px solid ${CREAM}`,
                  borderRadius: 999,
                  padding: "12px 30px",
                  opacity: pastBloqueeT,
                  transform: `translateY(${(1 - pastBloqueeT) * -16}px)`,
                }}
              >
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.chip,
                    fontWeight: 700,
                    color: CREAM,
                    textDecoration: "line-through",
                    textDecorationColor: CREAM,
                    textDecorationThickness: 4,
                  }}
                >
                  spermatogenèse bloquée
                </span>
              </div>
              <div style={{ position: "relative", width: 360, height: 430, display: "flex", justifyContent: "center" }}>
                {/* Buste schématique navy derrière le thermomètre */}
                <svg width="330" height="430" viewBox="0 0 320 430" style={{ position: "absolute", bottom: 0 }}>
                  <circle cx={160} cy={46} r={44} fill={SURFACE} stroke={CREAM} strokeWidth={4} />
                  <path
                    d="M42,102 C26,230 32,332 50,424 L270,424 C288,332 294,230 278,102 C226,78 94,78 42,102 Z"
                    fill={SURFACE}
                    stroke={CREAM}
                    strokeWidth={4}
                  />
                </svg>
                <div style={{ position: "relative", paddingTop: 52 }}>
                  <Thermometer t={colCentralT} color={CREAM} maxH={282} />
                </div>
              </div>
              <span style={{ fontFamily: FONTS.heading, fontSize: 40, fontWeight: 700, color: CREAM, textAlign: "center" }}>
                température centrale
              </span>
            </div>
          </div>

          {/* Muscles dartos / crémaster (coupe interne 16 s) */}
          <div
            style={{
              display: "flex",
              justifyContent: "center",
              gap: 40,
              opacity: musclesT,
              transform: `translateY(${(1 - musclesT) * 20}px)`,
            }}
          >
            <div
              style={{
                background: COLORS.panel.fill,
                border: `2px solid ${ORANGE}`,
                borderRadius: 18,
                padding: "18px 34px",
                display: "flex",
                alignItems: "center",
                gap: 20,
              }}
            >
              <DartosGlyph />
              <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
                <span style={{ fontFamily: FONTS.heading, fontSize: 34, fontWeight: 700, color: CREAM }}>Muscle dartos</span>
                <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, color: COLORS.text.muted }}>
                  rapproche / éloigne les testicules
                </span>
              </div>
              <div style={{ transform: `translateY(${osc}px)`, display: "flex", flexDirection: "column", alignItems: "center" }}>
                <SmartArrow direction="up" length={44} thickness={5} delay={BEATS.musclesAt + 6} />
                <SmartArrow direction="down" length={44} thickness={5} delay={BEATS.musclesAt + 12} />
              </div>
            </div>
            <div
              style={{
                background: COLORS.panel.fill,
                border: `2px solid ${CREAM}`,
                borderRadius: 18,
                padding: "18px 34px",
                display: "flex",
                alignItems: "center",
                gap: 20,
              }}
            >
              <CremasterGlyph />
              <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
                <span style={{ fontFamily: FONTS.heading, fontSize: 34, fontWeight: 700, color: CREAM }}>Muscle crémaster</span>
                <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, color: COLORS.text.muted }}>
                  thermostat vivant
                </span>
              </div>
              <div style={{ transform: `translateY(${-osc}px)`, display: "flex", flexDirection: "column", alignItems: "center" }}>
                <SmartArrow direction="up" length={44} thickness={5} delay={BEATS.musclesAt + 9} />
                <SmartArrow direction="down" length={44} thickness={5} delay={BEATS.musclesAt + 15} />
              </div>
            </div>
          </div>

          <div style={{ position: "absolute", top: 108, right: 72, opacity: 0.9 }}>
            <Icon name="thermometer" size={52} color={CREAM} delay={0} />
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

export const S09_CONCEPT_META = {
  id: "appareil-reproducteur-homme-s09-concept",
  durationInFrames: 675,
  component: S09Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Position scrotale et température — concept (22,5 s)",
};
