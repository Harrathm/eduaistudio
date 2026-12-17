import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S12 — Du canal déférent à l'urètre (diagram fr, LTR, 26 s / 780 images).
 *
 * Lecture visuelle (storyboard) : trois vignettes horizontales reliées par une
 * flèche orange continue (tracée derrière les cartes, visible dans les
 * intervalles). Vignette 1 : canal déférent remontant du scrotum dans le
 * cordon spermatique. Vignette 2 : canal éjaculateur court au confluent de la
 * vésicule séminale. Vignette 3 : urètre en trois segments de teintes
 * distinctes (prostatique, membraneux, pénien) avec « 16–20 cm ». Sous la
 * vignette 3, badge navy clair : « urine et sperme : conduit commun ».
 *
 * Mouvement : vignettes en stagger 8 images ; flèche continue tracée en
 * 18 images ; les trois segments de l'urètre se colorent à 6 images d'écart ;
 * coupes internes toutes les 4 s (bordure active); ease-out-expo, aucun
 * rebond. Transitions : slide in / fade out.
 * Déviation documentée : l'icône « membrane » du catalogue (membrane
 * plasmique) n'est pas utilisée — sémantique étrangère au segment membraneux.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;
const ORANGE60 = COLORS.orange.o60;
const ORANGE80 = COLORS.brand.secondary;
const MUTED = COLORS.text.muted;

const BEATS = {
  vigStagger: 8,
  vigIn: 14,
  arrowAt: 48,
  arrowDraw: 18,
  segAt: 390, // 13 s — les segments se colorent à 6 images d'écart
  segIn: 12,
  chipAt: 420,
  badgeAt: 630, // 21 s
  badgeIn: 14,
  exitFade: 8,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

const VignetteTitle: React.FC<{ children: React.ReactNode; chip?: string; chipT?: number }> = ({ children, chip, chipT }) => (
  <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", gap: 12, padding: "20px 26px 4px" }}>
    <span style={{ fontFamily: FONTS.heading, fontSize: 36, fontWeight: 700, color: ORANGE }}>{children}</span>
    {chip ? (
      <span
        style={{
          fontFamily: FONTS.body,
          fontSize: TEXT_SIZES.chip,
          fontWeight: 700,
          color: DEEP,
          background: ORANGE60,
          borderRadius: 999,
          padding: "6px 18px",
          opacity: chipT ?? 0,
          whiteSpace: "nowrap",
        }}
      >
        {chip}
      </span>
    ) : null}
  </div>
);

export const S12Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const vigT = (i: number) => fadeIn(frame, 4 + i * BEATS.vigStagger, BEATS.vigIn);
  const arrowT = fadeIn(frame, BEATS.arrowAt, BEATS.arrowDraw);
  const segT = (i: number) => fadeIn(frame, BEATS.segAt + i * 6, BEATS.segIn);
  const chipT = fadeIn(frame, BEATS.chipAt, 12);
  const badgeT = fadeIn(frame, BEATS.badgeAt, BEATS.badgeIn);

  // Coupes internes toutes les 4 s (120 images) : bordure active qui se déplace
  const activePulse = (cutStart: number, cutEnd: number) =>
    fadeIn(frame, cutStart, 10) * (1 - fadeIn(frame, cutEnd, 10));
  const borders = [
    2 + 2.5 * activePulse(0, 120),
    2 + 2.5 * activePulse(120, 240),
    2 + 2.5 * activePulse(240, durationInFrames),
  ];

  const cardBase: React.CSSProperties = {
    width: 540,
    background: COLORS.panel.fill,
    borderRadius: 18,
    overflow: "hidden",
    flexShrink: 0,
  };

  return (
    <AbsoluteFill>
      <SceneShell chapter="Les voies spermatiques" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "110px 64px 40px",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <div style={{ position: "relative", width: 1760 }}>
            {/* Flèche orange continue (derrière les vignettes, tracée en 18 images) */}
            <svg
              width="1760"
              height="560"
              viewBox="0 0 1760 560"
              style={{ position: "absolute", left: 0, top: 70, overflow: "visible" }}
            >
              <path
                d="M-30,240 L1735,240"
                stroke={ORANGE}
                strokeWidth={7}
                strokeLinecap="round"
                fill="none"
                pathLength={100}
                strokeDasharray={100}
                strokeDashoffset={100 * (1 - arrowT)}
              />
              <polygon points="1735,240 1712,228 1712,252" fill={ORANGE} opacity={arrowT} />
            </svg>

            <div style={{ position: "relative", display: "flex", gap: 70, zIndex: 1 }}>
              {/* Vignette 1 — canal déférent / cordon spermatique */}
              <div style={{ ...cardBase, border: `${borders[0]}px solid ${frame < 120 ? ORANGE : COLORS.panel.border}`, opacity: vigT(0), transform: `translateY(${(1 - vigT(0)) * 24}px)` }}>
                <VignetteTitle>Canal déférent</VignetteTitle>
                <div style={{ position: "relative" }}>
                  <svg width="540" height="380" viewBox="0 0 540 380" style={{ display: "block" }}>
                    {/* cordon spermatique : gaines pointillées autour du canal */}
                    <path d="M96,268 C126,205 158,152 218,112 C268,80 308,58 348,38" fill="none" stroke={CREAM} strokeWidth={3} strokeDasharray="9 8" opacity={0.75} />
                    <path d="M124,282 C152,222 186,170 244,128 C292,96 330,74 368,54" fill="none" stroke={CREAM} strokeWidth={3} strokeDasharray="9 8" opacity={0.75} />
                    {/* canal déférent remontant */}
                    <path d="M110,275 C139,214 172,161 231,120 C280,88 320,66 358,46" fill="none" stroke={ORANGE} strokeWidth={10} strokeLinecap="round" />
                    {/* scrotum + testicule */}
                    <ellipse cx={110} cy={312} rx={74} ry={56} fill={SURFACE} stroke={CREAM} strokeWidth={4} />
                    <ellipse cx={110} cy={312} rx={28} ry={36} fill={ORANGE} opacity={0.9} />
                  </svg>
                  <DiagramLabel x={20} y={86} text="Scrotum" side="right" linkLength={60} delay={10} />
                  <DiagramLabel x={44} y={34} text="Cordon spermatique" side="right" linkLength={60} delay={22} />
                </div>
              </div>

              {/* Vignette 2 — confluent / canal éjaculateur */}
              <div style={{ ...cardBase, border: `${borders[1]}px solid ${frame >= 120 && frame < 240 ? ORANGE : COLORS.panel.border}`, opacity: vigT(1), transform: `translateY(${(1 - vigT(1)) * 24}px)` }}>
                <VignetteTitle>Canal éjaculateur</VignetteTitle>
                <div style={{ position: "relative" }}>
                  <svg width="540" height="380" viewBox="0 0 540 380" style={{ display: "block" }}>
                    {/* vésicule séminale : sac lobulé */}
                    <g fill={SURFACE} stroke={CREAM} strokeWidth={4}>
                      <ellipse cx={352} cy={78} rx={52} ry={42} />
                      <ellipse cx={408} cy={96} rx={46} ry={38} />
                      <ellipse cx={378} cy={128} rx={44} ry={36} />
                    </g>
                    {/* conduit de la vésicule */}
                    <path d="M352,150 C322,178 278,196 238,208" fill="none" stroke={CREAM} strokeWidth={8} strokeLinecap="round" />
                    {/* canal déférent arrivant */}
                    <path d="M30,96 C110,118 180,158 238,208" fill="none" stroke={ORANGE} strokeWidth={9} strokeLinecap="round" opacity={0.85} />
                    {/* canal éjaculateur : segment court et épais */}
                    <path d="M238,208 C282,244 326,272 380,296" fill="none" stroke={ORANGE} strokeWidth={15} strokeLinecap="round" />
                  </svg>
                  <DiagramLabel x={73} y={24} text="Vésicule séminale" side="left" linkLength={56} delay={130} />
                  <DiagramLabel x={52} y={66} text="Confluent court" side="right" linkLength={40} delay={140} />
                </div>
              </div>

              {/* Vignette 3 — urètre en trois segments */}
              <div style={{ display: "flex", flexDirection: "column", gap: 18 }}>
                <div style={{ ...cardBase, border: `${borders[2]}px solid ${frame >= 240 ? ORANGE : COLORS.panel.border}`, opacity: vigT(2), transform: `translateY(${(1 - vigT(2)) * 24}px)` }}>
                  <VignetteTitle chip="16–20 cm" chipT={chipT}>
                    Urètre
                  </VignetteTitle>
                  <div style={{ position: "relative" }}>
                    <svg width="540" height="380" viewBox="0 0 540 380" style={{ display: "block" }}>
                      {/* prostate autour du segment prostatique */}
                      <ellipse cx={128} cy={152} rx={88} ry={64} fill={SURFACE} stroke={MUTED} strokeWidth={3.5} />
                      {/* pénis autour du segment pénien */}
                      <rect x={245} y={208} width={270} height={56} rx={28} fill={SURFACE} stroke={CREAM} strokeWidth={3.5} transform="rotate(33 380 236)" />
                      {/* tube urétral de base (crème) */}
                      <path d="M52,152 L196,152 L278,178 L492,308" fill="none" stroke={CREAM} strokeWidth={15} strokeLinecap="round" strokeLinejoin="round" />
                      {/* segments colorés (6 images d'écart) */}
                      <path d="M52,152 L196,152" fill="none" stroke={ORANGE} strokeWidth={15} strokeLinecap="round" opacity={segT(0)} />
                      <path d="M196,152 L278,178" fill="none" stroke={ORANGE60} strokeWidth={15} strokeLinecap="round" opacity={segT(1)} />
                      <path d="M278,178 L492,308" fill="none" stroke={ORANGE80} strokeWidth={15} strokeLinecap="round" opacity={segT(2)} />
                    </svg>
                    {/* légendes des trois segments */}
                    <span style={{ position: "absolute", left: "4%", top: "58%", fontFamily: FONTS.body, fontSize: 24, fontWeight: 700, color: ORANGE, opacity: segT(0) }}>
                      Prostatique
                    </span>
                    <span style={{ position: "absolute", left: "36%", top: "30%", fontFamily: FONTS.body, fontSize: 24, fontWeight: 700, color: ORANGE60, opacity: segT(1) }}>
                      Membraneux
                    </span>
                    <span style={{ position: "absolute", left: "62%", top: "79%", fontFamily: FONTS.body, fontSize: 24, fontWeight: 700, color: ORANGE80, opacity: segT(2) }}>
                      Pénien
                    </span>
                  </div>
                </div>
                {/* Badge conduit commun (sous la vignette 3) */}
                <div
                  style={{
                    background: SURFACE,
                    border: `2px solid ${CREAM}`,
                    borderRadius: 999,
                    padding: "12px 28px",
                    textAlign: "center",
                    opacity: badgeT,
                    transform: `translateY(${(1 - badgeT) * 16}px)`,
                  }}
                >
                  <span style={{ fontFamily: FONTS.heading, fontSize: 30, fontWeight: 700, color: CREAM }}>
                    urine et sperme : conduit commun
                  </span>
                </div>
              </div>
            </div>

            {/* Têtes de flèches dans les intervalles (au-dessus des cartes) */}
            <svg
              width="1760"
              height="560"
              viewBox="0 0 1760 560"
              style={{ position: "absolute", left: 0, top: 70, overflow: "visible", pointerEvents: "none" }}
            >
              <polygon points="578,240 554,227 554,253" fill={ORANGE} opacity={arrowT} />
              <polygon points="1188,240 1164,227 1164,253" fill={ORANGE} opacity={arrowT} />
            </svg>
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="slide" direction="in" duration={12} />
      <Sequence from={durationInFrames - BEATS.exitFade} durationInFrames={BEATS.exitFade} layout="none" name="Sortie — fondu">
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S12_DIAGRAM_META = {
  id: "appareil-reproducteur-homme-s12-diagram",
  durationInFrames: 780,
  component: S12Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Du canal déférent à l'urètre — diagram (26,0 s)",
};
