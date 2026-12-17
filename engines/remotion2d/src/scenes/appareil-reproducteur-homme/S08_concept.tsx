import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S08 — Tissu interstitiel : les cellules de Leydig (concept fr, LTR, 24 s / 720 images).
 *
 * Lecture visuelle (storyboard) : deux panneaux séparés par un filet vertical
 * crème. À gauche, deux tubules en coupe ; entre eux un couloir interstitiel
 * navy clair où courent des capillaires orange sombre et des cellules de
 * Leydig rondes en orange plein, étiquetées. À droite, une flèche orange part
 * d'une cellule de Leydig vers un capillaire, avec « Testostérone » et
 * « ≈ 700 ng/100 mL » en orange 60. En bas, deux badges opposés :
 * « Exocrine : tubules » et « Endocrine : Leydig ».
 *
 * Mouvement : le filet se trace en 12 images, les Leydig apparaissent en
 * stagger 6 ; la flèche hormone se trace en 10 images ; le chiffre compte de
 * 0 à 700 en 20 images (ease-out-expo, compteur local — CounterStat utilise
 * un spring non borné en durée) ; coupes internes à 5 s (panneau gauche,
 * étiquette « Tissu interstitiel ») et 13 s (badges). Transitions : fade/fade.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;
const ORANGE_SOMBRE = COLORS.brand.primaryDeep;
const ORANGE60 = COLORS.orange.o60;

const BEATS = {
  filet: 12,
  tubuleDraw: 16,
  capStart: 30,
  capDraw: 24,
  leydigStart: 54,
  labelLeydig: 84,
  interstitielAt: 150, // coupe 5 s — panneau gauche
  rightAt: 180, // 6 s — panneau hormone
  arrowAt: 198,
  countAt: 224,
  countDraw: 20,
  badgesAt: 390, // coupe 13 s
  badgesIn: 14,
  exitFade: 8,
} as const;

/** Cellules de Leydig dans le couloir interstitiel (x, y, r) — SVG 900×640. */
const LEYDIG = [
  { x: 450, y: 132, r: 34 },
  { x: 408, y: 252, r: 28 },
  { x: 492, y: 298, r: 30 },
  { x: 448, y: 425, r: 33 },
  { x: 415, y: 538, r: 27 },
] as const;

const polar = (cx: number, cy: number, deg: number, r: number) => {
  const a = (deg * Math.PI) / 180;
  return { x: cx + r * Math.cos(a), y: cy + r * Math.sin(a) };
};

const fadeIn = (frame: number, at: number, dur: number, ease = EASING) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: ease,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S08Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const filetT = fadeIn(frame, 0, BEATS.filet);
  const tubuleT = fadeIn(frame, 0, BEATS.tubuleDraw);
  const capT = fadeIn(frame, BEATS.capStart, BEATS.capDraw);
  const rightT = fadeIn(frame, BEATS.rightAt, 16);
  const badge1T = fadeIn(frame, BEATS.badgesAt, BEATS.badgesIn);
  const badge2T = fadeIn(frame, BEATS.badgesAt + 6, BEATS.badgesIn);

  const count = Math.round(
    interpolate(frame, [BEATS.countAt, BEATS.countAt + BEATS.countDraw], [0, 700], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }),
  );

  const germOpacity = (idx: number) => fadeIn(frame, 4 + (idx % 12) * 2, 9);
  const leydigOpacity = (i: number) => fadeIn(frame, BEATS.leydigStart + i * 6, 10);

  const tubule = (cx: number, key: string) => (
    <g key={key}>
      <circle
        cx={cx}
        cy={320}
        r={150}
        fill={SURFACE}
        stroke={CREAM}
        strokeWidth={5}
        pathLength={100}
        strokeDasharray={100}
        strokeDashoffset={100 * (1 - tubuleT)}
      />
      <circle cx={cx} cy={320} r={68} fill={DEEP} stroke={CREAM} strokeWidth={3} opacity={tubuleT} />
      {Array.from({ length: 10 }, (_, i) => {
        const p = polar(cx, 320, i * 36 + 8, 108);
        const n = polar(cx, 320, i * 36 + 8, 100);
        return (
          <g key={i} opacity={germOpacity(i + (key === "d" ? 7 : 0))}>
            <circle cx={p.x} cy={p.y} r={21} fill={CREAM} stroke={DEEP} strokeWidth={2} />
            <circle cx={n.x} cy={n.y} r={7} fill={DEEP} opacity={0.75} />
          </g>
        );
      })}
    </g>
  );

  return (
    <AbsoluteFill>
      <SceneShell chapter="Le testicule : de l'organe au tubule" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "104px 64px 40px",
            display: "flex",
            flexDirection: "column",
            gap: 26,
          }}
        >
          <div style={{ flex: 1, display: "flex", alignItems: "stretch" }}>
            {/* Panneau gauche : tubules + couloir interstitiel */}
            <div style={{ position: "relative", width: 1020, flexShrink: 0 }}>
              <svg width="900" height="640" viewBox="0 0 900 640" style={{ width: "100%", height: "100%" }}>
                {/* Couloir interstitiel (navy clair) */}
                <rect x={318} y={18} width={264} height={604} rx={16} fill={SURFACE} opacity={tubuleT} />
                {tubule(165, "g")}
                {tubule(735, "d")}

                {/* Capillaires orange sombre dans le couloir */}
                <path
                  d="M392,40 C372,150 412,240 392,350 C374,450 410,530 394,612"
                  fill="none"
                  stroke={ORANGE_SOMBRE}
                  strokeWidth={11}
                  strokeLinecap="round"
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * (1 - capT)}
                />
                <path
                  d="M508,40 C528,150 488,240 508,350 C526,450 490,530 506,612"
                  fill="none"
                  stroke={ORANGE_SOMBRE}
                  strokeWidth={11}
                  strokeLinecap="round"
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * (1 - capT)}
                />

                {/* Cellules de Leydig (orange plein, stagger 6) */}
                {LEYDIG.map((c, i) => (
                  <g key={i} opacity={leydigOpacity(i)}>
                    <circle cx={c.x} cy={c.y} r={c.r} fill={ORANGE} stroke={CREAM} strokeWidth={2.5} />
                    <circle cx={c.x - c.r * 0.18} cy={c.y - c.r * 0.15} r={c.r * 0.34} fill={DEEP} opacity={0.8} />
                  </g>
                ))}
              </svg>

              <DiagramLabel x={50} y={21} text="Cellules de Leydig" side="left" linkLength={86} delay={BEATS.labelLeydig} />
              <DiagramLabel x={50} y={78} text="Tissu interstitiel" side="right" linkLength={86} delay={BEATS.interstitielAt} />
            </div>

            {/* Filet vertical crème séparateur (12 images) */}
            <div
              style={{
                width: 4,
                margin: "12px 30px",
                background: CREAM,
                borderRadius: 2,
                transform: `scaleY(${filetT})`,
                transformOrigin: "center",
              }}
            />

            {/* Panneau droit : Leydig → capillaire, testostérone */}
            <div
              style={{
                flex: 1,
                background: COLORS.panel.fill,
                border: `3px solid ${ORANGE}`,
                borderRadius: 18,
                padding: "36px 40px",
                display: "flex",
                flexDirection: "column",
                gap: 30,
                opacity: rightT,
                justifyContent: "center",
              }}
            >
              <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
                <Icon name="hormone" size={58} color={ORANGE} delay={BEATS.rightAt} />
                <span style={{ fontFamily: FONTS.heading, fontSize: TEXT_SIZES.subtitle, fontWeight: 700, color: ORANGE }}>
                  Testostérone
                </span>
              </div>

              <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
                {/* Cellule de Leydig schématique */}
                <div
                  style={{
                    width: 118,
                    height: 118,
                    borderRadius: "50%",
                    background: ORANGE,
                    border: `3px solid ${CREAM}`,
                    position: "relative",
                    flexShrink: 0,
                  }}
                >
                  <div
                    style={{
                      position: "absolute",
                      width: 40,
                      height: 40,
                      borderRadius: "50%",
                      background: DEEP,
                      opacity: 0.8,
                      left: 30,
                      top: 28,
                    }}
                  />
                </div>
                <SmartArrow direction="right" length={210} thickness={6} delay={BEATS.arrowAt} />
                {/* Capillaire (orange sombre) */}
                <div
                  style={{
                    width: 42,
                    height: 190,
                    borderRadius: 999,
                    background: ORANGE_SOMBRE,
                    flexShrink: 0,
                    position: "relative",
                    overflow: "hidden",
                  }}
                >
                  <div style={{ position: "absolute", left: 10, top: 0, width: 12, height: "100%", background: CREAM, opacity: 0.35 }} />
                </div>
              </div>

              <div>
                <span style={{ fontFamily: FONTS.heading, fontSize: 60, fontWeight: 800, color: ORANGE60 }}>
                  ≈ {count} ng/100 mL
                </span>
                <div style={{ marginTop: 8 }}>
                  <span
                    style={{
                      fontFamily: FONTS.body,
                      fontSize: TEXT_SIZES.chip,
                      fontWeight: 600,
                      color: CREAM,
                      background: `${ORANGE_SOMBRE}26`,
                      border: `1px solid ${ORANGE_SOMBRE}`,
                      borderRadius: 999,
                      padding: "8px 22px",
                    }}
                  >
                    testostéronémie · adulte
                  </span>
                </div>
              </div>
            </div>
          </div>

          {/* Badges opposés (coupe 13 s) */}
          <div style={{ display: "flex", justifyContent: "center", gap: 44 }}>
            <div
              style={{
                background: COLORS.panel.fill,
                border: `2px solid ${CREAM}`,
                borderRadius: 999,
                padding: "16px 40px",
                display: "flex",
                alignItems: "baseline",
                gap: 14,
                opacity: badge1T,
                transform: `translateY(${(1 - badge1T) * 18}px)`,
              }}
            >
              <span style={{ fontFamily: FONTS.heading, fontSize: 36, fontWeight: 700, color: CREAM }}>Exocrine : tubules</span>
              <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, color: COLORS.text.muted }}>spermatozoïdes</span>
            </div>
            <div
              style={{
                background: `${ORANGE}22`,
                border: `2px solid ${ORANGE}`,
                borderRadius: 999,
                padding: "16px 40px",
                display: "flex",
                alignItems: "baseline",
                gap: 14,
                opacity: badge2T,
                transform: `translateY(${(1 - badge2T) * 18}px)`,
              }}
            >
              <span style={{ fontFamily: FONTS.heading, fontSize: 36, fontWeight: 700, color: ORANGE }}>Endocrine : Leydig</span>
              <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, color: CREAM }}>testostérone</span>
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

export const S08_CONCEPT_META = {
  id: "appareil-reproducteur-homme-s08-concept",
  durationInFrames: 720,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Tissu interstitiel : les cellules de Leydig — concept (24,0 s)",
};
