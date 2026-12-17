import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S13 — Les trois glandes annexes (comparison fr, LTR, 41,5 s / 1245 images).
 *
 * Lecture visuelle (storyboard) : trois robinets schématiques versent dans un
 * même récipient crème central (large cuve sous les trois robinets, remplie
 * par couches successives). Vésicules séminales (orange 60, mention
 * « fructose »), prostate (orange 100, « liquide alcalin et laiteux »,
 * « ≈ 20 g »), glandes de Cowper (crème, « liquide clair avant l'éjaculation
 * — lubrifie et neutralise l'urine »). À droite, colonne de chiffres alignés :
 * « 2–5 mL », « pH 7,2–8,0 ». En bas, un trait crème sépare « sécrétions » et
 * « spermatozoïdes », avec des barres montrant la part volumique des
 * sécrétions ; correctif : aucune glande ne produit de spermatozoïdes.
 *
 * Mouvement : les trois robinets entrent en stagger 6 images ; chaque jet se
 * remplit en 12 images ; coupes internes à 0 s (vésicules), 10 s (prostate),
 * 20 s (Cowper et mention pré-éjaculatoire), 30 s (chiffres et correctif) ;
 * les chiffres comptent en 18 images, badges de rôle à 8 s ; ease-out-expo.
 * Transitions : fade/fade.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;
const ORANGE60 = COLORS.orange.o60;

const BEATS = {
  jet1: 0, // coupe 0 s — vésicules
  rolesAt: 240, // 8 s — badges de rôle
  jet2: 300, // coupe 10 s — prostate
  jet3: 600, // coupe 20 s — Cowper
  statsAt: 900, // coupe 30 s — chiffres et barres
  countDraw: 18,
  correctifAt: 1110, // 37 s
  exitFade: 8,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** Robinet schématique (roue + corps + bec vers le bas-droite). */
const Tap: React.FC<{ color: string; opacity: number; ty: number }> = ({ color, opacity, ty }) => (
  <svg width="120" height="180" viewBox="0 0 120 180" style={{ opacity, transform: `translateY(${ty}px)` }}>
    <circle cx={58} cy={32} r={24} fill="none" stroke={color} strokeWidth={7} />
    <path d="M58,12 L58,52 M38,32 L78,32 M44,18 L72,46 M72,18 L44,46" stroke={color} strokeWidth={5} strokeLinecap="round" />
    <rect x={44} y={56} width={28} height={54} fill={SURFACE} stroke={CREAM} strokeWidth={4} />
    <path d="M58,108 L58,140 Q58,162 82,162" fill="none" stroke={CREAM} strokeWidth={16} strokeLinecap="round" />
    <rect x={70} y={150} width={26} height={18} rx={3} fill={color} />
  </svg>
);

const GLANDS = [
  {
    name: "Vésicules séminales",
    color: ORANGE60,
    mention: "liquide visqueux, riche en fructose",
    role: "carburant des spermatozoïdes",
    jetAt: BEATS.jet1,
    nextAt: BEATS.jet2,
    layerH: 110,
  },
  {
    name: "Prostate",
    color: ORANGE,
    mention: "liquide alcalin et laiteux · ≈ 20 g",
    role: "neutralise l'acidité vaginale",
    jetAt: BEATS.jet2,
    nextAt: BEATS.jet3,
    layerH: 95,
  },
  {
    name: "Glandes de Cowper",
    color: CREAM,
    mention: "liquide clair avant l'éjaculation — lubrifie et neutralise l'urine",
    role: "lubrifie l'urètre",
    jetAt: BEATS.jet3,
    nextAt: BEATS.statsAt,
    layerH: 34,
  },
] as const;

const COL_X = [250, 800, 1350]; // centres des robinets (conteneur 1792)
const VESSEL = { x: 150, w: 1200, top: 430, bottom: 685 };

export const S13Comparison: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const tapT = (i: number) => fadeIn(frame, i * 6, 14);
  const jetReveal = (i: number) => fadeIn(frame, GLANDS[i].jetAt, 12);
  const jetFlow = (i: number) =>
    fadeIn(frame, GLANDS[i].jetAt + 12, 10) * (1 - fadeIn(frame, GLANDS[i].nextAt, 10));
  const layerT = (i: number) => fadeIn(frame, GLANDS[i].jetAt + 12, 24);
  const mentionT = (i: number) => fadeIn(frame, GLANDS[i].jetAt + 8, 12);
  const roleT = (i: number) => fadeIn(frame, BEATS.rolesAt + i * 6, 12);
  const statsT = fadeIn(frame, BEATS.statsAt, BEATS.countDraw);
  const barT = fadeIn(frame, BEATS.statsAt, 30);
  const spermSegT = fadeIn(frame, BEATS.statsAt + 18, 12);
  const correctifT = fadeIn(frame, BEATS.correctifAt, 14);

  const volCount = Math.round(
    interpolate(frame, [BEATS.statsAt, BEATS.statsAt + BEATS.countDraw], [0, 5], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }),
  );
  const phCount = interpolate(frame, [BEATS.statsAt, BEATS.statsAt + BEATS.countDraw], [0, 8], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const countingDone = frame >= BEATS.statsAt + BEATS.countDraw;

  // hauteurs cumulées des couches dans la cuve
  const h1 = GLANDS[0].layerH * layerT(0);
  const h2 = GLANDS[1].layerH * layerT(1);
  const h3 = GLANDS[2].layerH * layerT(2);

  return (
    <AbsoluteFill>
      <SceneShell chapter="Glandes annexes et organes externes" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "96px 64px 28px",
            display: "flex",
            justifyContent: "center",
          }}
        >
          <div style={{ position: "relative", width: 1792, height: 880 }}>
            {/* Jets + cuve centrale (SVG maître) */}
            <svg width="1792" height="880" viewBox="0 0 1792 880" style={{ position: "absolute", inset: 0, overflow: "visible" }}>
              <defs>
                <clipPath id="s13-vessel">
                  <rect x={VESSEL.x + 6} y={VESSEL.top + 6} width={VESSEL.w - 12} height={VESSEL.bottom - VESSEL.top - 10} />
                </clipPath>
              </defs>

              {/* couches liquidiennes (remplissage par gland cut) */}
              <g clipPath="url(#s13-vessel)">
                <rect x={VESSEL.x} y={VESSEL.bottom - h1} width={VESSEL.w} height={h1} fill={ORANGE60} />
                <rect x={VESSEL.x} y={VESSEL.bottom - h1 - h2} width={VESSEL.w} height={h2} fill={ORANGE} />
                <rect x={VESSEL.x} y={VESSEL.bottom - h1 - h2 - h3} width={VESSEL.w} height={h3} fill={CREAM} opacity={0.92} />
              </g>

              {/* jets : révélation 12 images puis flux pointillé */}
              {COL_X.map((cx, i) => {
                const x = cx + 22;
                return (
                  <g key={i}>
                    <path
                      d={`M${x},182 L${x},${VESSEL.top}`}
                      stroke={GLANDS[i].color}
                      strokeWidth={7}
                      strokeLinecap="round"
                      fill="none"
                      pathLength={100}
                      strokeDasharray={100}
                      strokeDashoffset={100 * (1 - jetReveal(i))}
                    />
                    <path
                      d={`M${x},182 L${x},${VESSEL.top}`}
                      stroke={GLANDS[i].color}
                      strokeWidth={7}
                      strokeLinecap="round"
                      fill="none"
                      strokeDasharray="14 12"
                      strokeDashoffset={-(frame * 2) % 26}
                      opacity={jetFlow(i)}
                    />
                  </g>
                );
              })}

              {/* cuve crème */}
              <path
                d={`M${VESSEL.x},${VESSEL.top} L${VESSEL.x},${VESSEL.bottom - 18} Q${VESSEL.x},${VESSEL.bottom} ${VESSEL.x + 26},${VESSEL.bottom} L${VESSEL.x + VESSEL.w - 26},${VESSEL.bottom} Q${VESSEL.x + VESSEL.w},${VESSEL.bottom} ${VESSEL.x + VESSEL.w},${VESSEL.bottom - 18} L${VESSEL.x + VESSEL.w},${VESSEL.top}`}
                fill="none"
                stroke={CREAM}
                strokeWidth={5}
              />
              <line x1={VESSEL.x - 22} y1={VESSEL.top} x2={VESSEL.x + VESSEL.w + 22} y2={VESSEL.top} stroke={CREAM} strokeWidth={6} strokeLinecap="round" />
            </svg>

            {/* Robinets + noms + mentions + badges de rôle */}
            {GLANDS.map((g, i) => (
              <div key={g.name} style={{ position: "absolute", left: COL_X[i] - 62, top: 16, width: 460 }}>
                <div style={{ display: "flex", gap: 14, alignItems: "flex-start" }}>
                  <div style={{ flexShrink: 0, marginLeft: (COL_X[i] - (COL_X[i] - 62) - 62) }}>
                    <Tap color={g.color} opacity={tapT(i)} ty={(1 - tapT(i)) * 18} />
                  </div>
                </div>
                <div style={{ position: "absolute", left: 150, top: 22, width: 320, opacity: Math.max(tapT(i), mentionT(i) * 0) }}>
                  <div
                    style={{
                      fontFamily: FONTS.heading,
                      fontSize: 35,
                      fontWeight: 700,
                      color: g.color,
                      lineHeight: 1.12,
                      opacity: tapT(i),
                    }}
                  >
                    {g.name}
                  </div>
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontSize: 25,
                      color: COLORS.text.secondary,
                      lineHeight: 1.3,
                      marginTop: 8,
                      opacity: mentionT(i),
                    }}
                  >
                    {g.mention}
                  </div>
                  <div
                    style={{
                      display: "inline-block",
                      marginTop: 12,
                      background: `${g.color}26`,
                      border: `2px solid ${g.color}`,
                      borderRadius: 999,
                      padding: "7px 20px",
                      opacity: roleT(i),
                      transform: `translateY(${(1 - roleT(i)) * 10}px)`,
                    }}
                  >
                    <span style={{ fontFamily: FONTS.body, fontSize: 23, fontWeight: 700, color: g.color }}>{g.role}</span>
                  </div>
                </div>
              </div>
            ))}

            {/* Colonne de chiffres (droite, coupe 30 s) */}
            <div style={{ position: "absolute", right: 0, top: 330, width: 330, opacity: statsT }}>
              <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 26 }}>
                <Icon name="hormone" size={44} color={ORANGE} delay={BEATS.statsAt} />
                <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, fontWeight: 600, color: COLORS.text.muted }}>
                  éjaculat
                </span>
              </div>
              <div style={{ marginBottom: 44 }}>
                <div style={{ fontFamily: FONTS.heading, fontSize: 58, fontWeight: 800, color: ORANGE, lineHeight: 1.05 }}>
                  {countingDone ? "2–5 mL" : `${volCount} mL`}
                </div>
                <div style={{ fontFamily: FONTS.body, fontSize: 25, color: COLORS.text.secondary, marginTop: 6 }}>par éjaculat</div>
              </div>
              <div>
                <div style={{ fontFamily: FONTS.heading, fontSize: 58, fontWeight: 800, color: CREAM, lineHeight: 1.05 }}>
                  {countingDone ? "pH 7,2–8,0" : `pH ${phCount.toFixed(1).replace(".", ",")}`}
                </div>
                <div style={{ fontFamily: FONTS.body, fontSize: 25, color: COLORS.text.secondary, marginTop: 6 }}>du sperme</div>
              </div>
            </div>

            {/* Barre volumique : sécrétions vs spermatozoïdes */}
            <div style={{ position: "absolute", left: 150, top: 712, width: 1492 }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline", marginBottom: 10 }}>
                <span style={{ fontFamily: FONTS.body, fontSize: 26, fontWeight: 700, color: ORANGE60, opacity: barT }}>
                  sécrétions — l'essentiel du volume
                </span>
                <span style={{ fontFamily: FONTS.body, fontSize: 25, fontWeight: 700, color: CREAM, opacity: spermSegT }}>
                  spermatozoïdes
                </span>
              </div>
              <div style={{ position: "relative", height: 52 }}>
                <div
                  style={{
                    position: "absolute",
                    left: 0,
                    top: 0,
                    width: "92%",
                    height: "100%",
                    display: "flex",
                    borderRadius: "10px 0 0 10px",
                    overflow: "hidden",
                    transform: `scaleX(${barT})`,
                    transformOrigin: "left",
                  }}
                >
                  <div style={{ width: "60%", background: ORANGE60 }} />
                  <div style={{ width: "32%", background: ORANGE }} />
                  <div style={{ flex: 1, background: CREAM, opacity: 0.85 }} />
                </div>
                <div
                  style={{
                    position: "absolute",
                    left: "92%",
                    top: 0,
                    width: "8%",
                    height: "100%",
                    background: CREAM,
                    borderRadius: "0 10px 10px 0",
                    opacity: spermSegT,
                  }}
                />
                {/* trait crème séparateur */}
                <div
                  style={{
                    position: "absolute",
                    left: "92%",
                    top: -12,
                    width: 4,
                    height: 76,
                    background: CREAM,
                    transform: "translateX(-50%)",
                    opacity: barT,
                  }}
                />
              </div>
            </div>

            {/* Correctif (37 s) */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: 806,
                transform: `translateX(-50%) translateY(${(1 - correctifT) * 16}px)`,
                background: SURFACE,
                border: `2px solid ${CREAM}`,
                borderRadius: 999,
                padding: "12px 32px",
                display: "flex",
                alignItems: "center",
                gap: 16,
                opacity: correctifT,
              }}
            >
              <div
                style={{
                  width: 38,
                  height: 38,
                  borderRadius: "50%",
                  border: `3px solid ${CREAM}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONTS.heading,
                  fontSize: 26,
                  fontWeight: 700,
                  color: CREAM,
                  lineHeight: 1,
                }}
              >
                ×
              </div>
              <span style={{ fontFamily: FONTS.heading, fontSize: 31, fontWeight: 700, color: CREAM }}>
                aucune glande ne produit de spermatozoïdes
              </span>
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

export const S13_COMPARISON_META = {
  id: "appareil-reproducteur-homme-s13-comparison",
  durationInFrames: 1245,
  component: S13Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "Les trois glandes annexes — comparison (41,5 s)",
};
