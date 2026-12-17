import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S05 — Les organes externes : scrotum et pénis (diagram fr, LTR, 24,5 s / 735 images).
 *
 * Lecture visuelle (storyboard) : deux zones. À gauche, silhouette masculine de
 * profil en aplats navy/crème — seuls le scrotum et le pénis sont en orange.
 * À droite, deux cartes empilées (icône crème, titre orange) : « Scrotum »
 * (enveloppe musculo-cutanée contenant les testicules) et « Pénis » (organe de
 * copulation traversé par l'urètre). Une frise verticale à droite marque
 * « 7e–8e mois » ; une flèche orange descend de l'abdomen vers le scrotum.
 *
 * Mouvement : silhouette en fondu 10 images, cartes en stagger 6 ; coupes
 * internes à 5 s (cartes) et 14 s (frise de descente, flèche tracée en 12
 * images) ; zoom continu ≤ 106 % ; sortie en fondu 8 images.
 * Transitions : in = slide, out = fade.
 */

const STROKE = COLORS.text.secondary;
const FILL = COLORS.panel.fill;
const ORANGE = COLORS.brand.primary;
const CREAM = COLORS.text.secondary;

const BEATS = {
  silFade: 10,
  card1At: 20,
  card2At: 26,
  cardIn: 12,
  card1Active: 150,
  card2Active: 300,
  friseAt: 420,
  friseDraw: 24,
  exitFade: 8,
} as const;

/** Glyph pénis schématique (aucune icône pénis dans le catalogue Icon) — trait crème. */
const PenisGlyph: React.FC = () => (
  <svg width="72" height="72" viewBox="0 0 64 64" aria-hidden>
    <path
      d="M12,20 C26,22 42,31 52,42 C57,47 52,56 44,53 C31,49 18,37 12,28 Z"
      fill="none"
      stroke={CREAM}
      strokeWidth={4}
      strokeLinejoin="round"
    />
    <path d="M19,25 C29,29 38,37 45,46" fill="none" stroke={CREAM} strokeWidth={3} strokeLinecap="round" />
  </svg>
);

export const S05Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const silIn = interpolate(frame, [0, BEATS.silFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const zoom = interpolate(frame, [0, durationInFrames], [1, 1.05], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const friseT = interpolate(frame, [BEATS.friseAt, BEATS.friseAt + BEATS.friseDraw], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const chipIn = interpolate(frame, [BEATS.friseAt + 24, BEATS.friseAt + 38], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const cardState = (at: number, activeAt: number) => {
    const t = interpolate(frame, [at, at + BEATS.cardIn], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    const border = interpolate(frame, [activeAt, activeAt + 12], [2, 4.5], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    return { t, border };
  };
  const c1 = cardState(BEATS.card1At, BEATS.card1Active);
  const c2 = cardState(BEATS.card2At, BEATS.card2Active);

  const cardStyle = (t: number, border: number): React.CSSProperties => ({
    display: "flex",
    alignItems: "center",
    gap: 24,
    background: COLORS.panel.fill,
    border: `${border}px solid ${frame >= BEATS.card1Active ? ORANGE : COLORS.panel.border}`,
    borderRadius: 18,
    padding: "28px 32px",
    opacity: t,
    transform: `translateX(${(1 - t) * 36}px)`,
  });

  return (
    <AbsoluteFill>
      <SceneShell chapter="Vue d'ensemble : organes internes et externes" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            transform: `scale(${zoom})`,
          }}
        >
          <div style={{ display: "flex", alignItems: "center", gap: 48, height: "100%" }}>
            {/* Zone gauche : silhouette de profil, scrotum et pénis en orange */}
            <div style={{ position: "relative", width: 640, height: 780, flexShrink: 0 }}>
              <svg width="640" height="780" viewBox="0 0 620 780" style={{ opacity: silIn }}>
                {/* Tête */}
                <circle cx="315" cy="108" r="60" fill={FILL} stroke={STROKE} strokeWidth={4} />
                {/* Torse + abdomen */}
                <path
                  d="M252,165 C238,285 242,385 264,478 L388,478 C402,382 400,272 380,178 C342,150 288,148 252,165 Z"
                  fill={FILL}
                  stroke={STROKE}
                  strokeWidth={4}
                />
                {/* Bras le long du torse */}
                <path
                  d="M292,205 C282,290 284,375 298,450 L330,446 C322,365 322,280 326,210 Z"
                  fill={FILL}
                  fillOpacity={0.55}
                  stroke={STROKE}
                  strokeWidth={3}
                />
                {/* Jambes */}
                <path d="M270,478 L262,742 L316,742 L326,478 Z" fill={FILL} stroke={STROKE} strokeWidth={4} />
                <path d="M336,478 L344,742 L396,742 L388,478 Z" fill={FILL} stroke={STROKE} strokeWidth={4} />
                {/* Pénis (orange) */}
                <path
                  d="M388,478 C430,492 468,520 492,548 C500,562 492,578 476,576 C440,566 405,540 384,512 C376,500 380,486 388,478 Z"
                  fill={ORANGE}
                  stroke={STROKE}
                  strokeWidth={3}
                />
                {/* Scrotum (orange) */}
                <ellipse cx="402" cy="624" rx="68" ry="60" fill={ORANGE} stroke={STROKE} strokeWidth={3} />
              </svg>

              {/* Flèche de descente abdomen → scrotum (tracée à la coupe 14 s) */}
              <div style={{ position: "absolute", left: "58%", top: "56%" }}>
                <SmartArrow direction="down" length={105} thickness={5} delay={BEATS.friseAt} />
              </div>

              <DiagramLabel x={72} y={70} text="Pénis" side="left" linkLength={90} delay={26} />
              <DiagramLabel x={69} y={81} text="Scrotum" side="left" linkLength={90} delay={20} />
            </div>

            {/* Zone droite : les deux cartes */}
            <div style={{ flex: 1, display: "flex", flexDirection: "column", gap: 36 }}>
              <div style={cardStyle(c1.t, c1.border)}>
                <div style={{ flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", width: 96, height: 96 }}>
                  <Icon name="testis" size={76} color={CREAM} delay={BEATS.card1At} />
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                  <span style={{ fontFamily: FONTS.heading, fontSize: TEXT_SIZES.subtitle, fontWeight: 700, color: ORANGE }}>
                    Scrotum
                  </span>
                  <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.caption, color: CREAM, lineHeight: 1.4 }}>
                    Enveloppe musculo-cutanée contenant les testicules
                  </span>
                </div>
              </div>
              <div style={cardStyle(c2.t, c2.border)}>
                <div style={{ flexShrink: 0, display: "flex", alignItems: "center", justifyContent: "center", width: 96, height: 96 }}>
                  <PenisGlyph />
                </div>
                <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                  <span style={{ fontFamily: FONTS.heading, fontSize: TEXT_SIZES.subtitle, fontWeight: 700, color: ORANGE }}>
                    Pénis
                  </span>
                  <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.caption, color: CREAM, lineHeight: 1.4 }}>
                    Organe de copulation traversé par l’urètre
                  </span>
                </div>
              </div>
            </div>

            {/* Frise verticale de descente (« 7e–8e mois ») */}
            <div
              style={{
                width: 190,
                flexShrink: 0,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 18,
                opacity: friseT,
              }}
            >
              <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 600, color: CREAM }}>Abdomen</span>
              <div
                style={{
                  width: 4,
                  height: 380,
                  background: ORANGE,
                  transform: `scaleY(${friseT})`,
                  transformOrigin: "top",
                  borderRadius: 2,
                }}
              />
              <div
                style={{
                  background: COLORS.panel.fill,
                  border: `2px solid ${ORANGE}`,
                  borderRadius: 999,
                  padding: "10px 22px",
                  opacity: chipIn,
                  transform: `translateY(${(1 - chipIn) * 10}px)`,
                }}
              >
                <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 700, color: ORANGE, whiteSpace: "nowrap" }}>
                  7e–8e mois
                </span>
              </div>
              <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 600, color: CREAM }}>Scrotum</span>
            </div>
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="slide" direction="in" duration={14} />
      <Sequence
        from={durationInFrames - BEATS.exitFade}
        durationInFrames={BEATS.exitFade}
        layout="none"
        name="Sortie — fondu"
      >
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S05_DIAGRAM_META = {
  id: "appareil-reproducteur-homme-s05-diagram",
  durationInFrames: 735,
  component: S05Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Les organes externes : scrotum et pénis — diagram (24,5 s)",
};
