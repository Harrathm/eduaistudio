import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S11 — L'épididyme : mûrir et stocker (concept fr, LTR, 25,5 s / 765 images).
 *
 * Lecture visuelle (storyboard) : gros plan — testicule en trait crème coiffé
 * d'un conduit orange pelotonné (spirale), déroulé en une longue ligne orange
 * qui sort du cadre à droite puis y revient. Trois zones délimitées par des
 * accolades crème étiquetées « Tête », « Corps », « Queue » ; sous chaque
 * zone, une pastille de rôle : « maturation », « mobilité »,
 * « réserve et stockage ». Aucun chiffre de longueur. En bas, bandeau navy
 * clair à croix crème : « pas de stockage dans le testicule ».
 *
 * Mouvement : la spirale se dessine en 20 images, le déroulé en 16 images ;
 * accolades en stagger 6, puis pastilles alignées (écart 6) ; bandeau
 * correctif à 18 s ; coupes internes à 0 s (spirale), 8 s (déroulé et zones),
 * 18 s (correctif) ; zoom ≤ 108 %. Transitions : fade in / slide out.
 */

const CREAM = COLORS.neutral.creme;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;

const BEATS = {
  testisDraw: 16,
  spiralDraw: 20,
  derouleAt: 240, // coupe 8 s
  derouleDraw: 16,
  braceAt: 262, // stagger 6
  pillAt: 292, // stagger 6
  bandeauAt: 540, // 18 s
  bandeauIn: 14,
  exitSlide: 12,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** Spirale du conduit pelotonné (points calculés, centre 210,105). */
const spiralPath = (() => {
  const pts: string[] = [];
  for (let i = 0; i <= 90; i++) {
    const t = i / 90;
    const a = t * Math.PI * 5.2;
    const r = 6 + t * 74;
    const x = 210 + r * Math.cos(a);
    const y = 105 + r * Math.sin(a) * 0.82;
    pts.push(`${i === 0 ? "M" : "L"}${x.toFixed(1)},${y.toFixed(1)}`);
  }
  return pts.join(" ");
})();

/** Ligne déroulée : sort à droite du cadre (x>1700) puis y revient (segment retour). */
const DERoule =
  "M282,102 C345,128 365,190 435,208 C520,228 560,200 650,215 " +
  "C760,232 820,205 930,218 C1040,230 1100,205 1210,218 C1330,232 1400,215 1500,222 " +
  "C1610,230 1690,245 1755,272 C1690,300 1610,322 1500,330 C1400,338 1330,325 1240,332 " +
  "C1150,338 1105,334 1062,335";

/** Accolade/délimiteur crème au-dessus d'une zone déroulée. */
const ZoneBracket: React.FC<{ label: string; leftPct: number; widthPct: number; top: number; opacity: number }> = ({
  label,
  leftPct,
  widthPct,
  top,
  opacity,
}) => (
  <div
    style={{
      position: "absolute",
      left: `${leftPct}%`,
      width: `${widthPct}%`,
      top,
      opacity,
      transform: `translateY(${(1 - opacity) * 10}px)`,
      textAlign: "center",
    }}
  >
    <div style={{ fontFamily: FONTS.heading, fontSize: 34, fontWeight: 700, color: CREAM, marginBottom: 4 }}>{label}</div>
    <div style={{ position: "relative", height: 14, borderTop: `3px solid ${CREAM}` }}>
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: 0,
          width: 3,
          height: 26,
          background: CREAM,
          opacity: 0.65,
          transform: "translateX(-50%)",
        }}
      />
    </div>
  </div>
);

const RolePill: React.FC<{ text: string; centerPct: number; opacity: number; accent: boolean }> = ({
  text,
  centerPct,
  opacity,
  accent,
}) => (
  <div
    style={{
      position: "absolute",
      left: `${centerPct}%`,
      top: 442,
      transform: `translateX(-50%) translateY(${(1 - opacity) * 14}px)`,
      background: accent ? ORANGE : COLORS.panel.fill,
      border: accent ? `2px solid ${ORANGE}` : `2px solid ${CREAM}`,
      borderRadius: 999,
      padding: "10px 28px",
      opacity,
      whiteSpace: "nowrap",
    }}
  >
    <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 700, color: accent ? COLORS.bg.deep : CREAM }}>
      {text}
    </span>
  </div>
);

export const S11Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const testisT = fadeIn(frame, 0, BEATS.testisDraw);
  const spiralT = fadeIn(frame, 0, BEATS.spiralDraw);
  const derouleT = fadeIn(frame, BEATS.derouleAt, BEATS.derouleDraw);
  const headT = fadeIn(frame, BEATS.derouleAt + BEATS.derouleDraw, 6);
  const bandeauT = fadeIn(frame, BEATS.bandeauAt, BEATS.bandeauIn);
  const zoom = interpolate(frame, [0, durationInFrames], [1, 1.05], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const brace = (i: number) => fadeIn(frame, BEATS.braceAt + i * 6, 12);
  const pill = (i: number) => fadeIn(frame, BEATS.pillAt + i * 6, 12);

  return (
    <AbsoluteFill>
      <SceneShell chapter="Les voies spermatiques" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "96px 64px 32px",
            display: "flex",
            flexDirection: "column",
            gap: 14,
          }}
        >
          <div
            style={{
              position: "relative",
              height: 590,
              flexShrink: 0,
              transform: `scale(${zoom})`,
              transformOrigin: "12% 50%",
            }}
          >
            <svg width="1700" height="560" viewBox="0 0 1700 560" style={{ width: "100%", height: "100%", display: "block" }}>
              {/* Testicule en trait crème */}
              <ellipse
                cx={210}
                cy={335}
                rx={148}
                ry={198}
                fill={SURFACE}
                stroke={CREAM}
                strokeWidth={5}
                pathLength={100}
                strokeDasharray={100}
                strokeDashoffset={100 * (1 - testisT)}
              />
              {/* Conduit pelotonné sur le testicule (spirale, 20 images) */}
              <path
                d={spiralPath}
                fill="none"
                stroke={ORANGE}
                strokeWidth={7}
                strokeLinecap="round"
                pathLength={100}
                strokeDasharray={100}
                strokeDashoffset={100 * (1 - spiralT)}
              />
              {/* Déroulé : longue ligne qui sort à droite puis revient (16 images, coupe 8 s) */}
              <path
                d={DERoule}
                fill="none"
                stroke={ORANGE}
                strokeWidth={7}
                strokeLinecap="round"
                pathLength={100}
                strokeDasharray={100}
                strokeDashoffset={100 * (1 - derouleT)}
              />
              {/* Tête de flèche à l'arrivée du segment retour */}
              <polygon points="1052,335 1080,324 1080,346" fill={ORANGE} opacity={headT} />
            </svg>

            <DiagramLabel x={12} y={19} text="Épididyme" side="right" linkLength={42} delay={26} />
            <DiagramLabel x={21} y={60} text="Testicule" side="right" linkLength={50} delay={12} />

            {/* Sens du trajet le long du déroulé */}
            <div style={{ position: "absolute", left: "47%", top: "34%" }}>
              <SmartArrow direction="right" length={150} thickness={5} delay={BEATS.derouleAt + 20} />
            </div>

            {/* Accolades des trois zones */}
            <ZoneBracket label="Tête" leftPct={25.3} widthPct={17.6} top={157} opacity={brace(0)} />
            <ZoneBracket label="Corps" leftPct={46.5} widthPct={23.5} top={157} opacity={brace(1)} />
            <ZoneBracket label="Queue" leftPct={64.7} widthPct={22.4} top={277} opacity={brace(2)} />

            {/* Pastilles de rôle alignées */}
            <RolePill text="maturation" centerPct={34} opacity={pill(0)} accent={false} />
            <RolePill text="mobilité" centerPct={58} opacity={pill(1)} accent={false} />
            <RolePill text="réserve et stockage" centerPct={79} opacity={pill(2)} accent />

            <div style={{ position: "absolute", left: "30%", top: "34%", opacity: derouleT }}>
              <Icon name="sperm" size={54} color={CREAM} delay={BEATS.derouleAt + 10} />
            </div>
          </div>

          {/* Bandeau correctif (18 s) */}
          <div style={{ display: "flex", justifyContent: "center", marginTop: "auto" }}>
            <div
              style={{
                background: SURFACE,
                border: `2px solid ${CREAM}`,
                borderRadius: 999,
                padding: "14px 36px",
                display: "flex",
                alignItems: "center",
                gap: 18,
                opacity: bandeauT,
                transform: `translateY(${(1 - bandeauT) * 20}px)`,
              }}
            >
              <div
                style={{
                  width: 44,
                  height: 44,
                  borderRadius: "50%",
                  border: `3px solid ${CREAM}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONTS.heading,
                  fontSize: 30,
                  fontWeight: 700,
                  color: CREAM,
                  lineHeight: 1,
                }}
              >
                ×
              </div>
              <span style={{ fontFamily: FONTS.heading, fontSize: 36, fontWeight: 700, color: CREAM }}>
                pas de stockage dans le testicule
              </span>
            </div>
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={8} />
      <Sequence
        from={durationInFrames - BEATS.exitSlide}
        durationInFrames={BEATS.exitSlide}
        layout="none"
        name="Sortie — glissement"
      >
        <TransitionStack kind="slide" direction="out" duration={BEATS.exitSlide} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S11_CONCEPT_META = {
  id: "appareil-reproducteur-homme-s11-concept",
  durationInFrames: 765,
  component: S11Concept as unknown as React.FC<Record<string, unknown>>,
  description: "L'épididyme : mûrir et stocker — concept (25,5 s)",
};
