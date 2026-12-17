import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { CounterStat } from "../../components/CounterStat";
import { FadeSlide } from "../../components/FadeSlide";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S12 — Différences moléculaires « 1 / 3 / 2 » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Trois comparaisons compactes alignées : Homme–Chien (1 substitution),
 *   Homme–Poule (3 différences), Chien–Poule (2 différences) ;
 *   chiffres clés en Orange 60 en dessous de chaque paire.
 *
 * Animation (images, theme.ts) :
 *   Titre : KineticTitle cascade dès frame 10 ;
 *   3 rangées compactes avec FadeSlide staggered 6 images selon onsets vocaux ;
 *   CounterStat chiffres clés 1 / 3 / 2 apparaissent aux onsets mots-clés.
 *
 * Layout compact : hauteur totale du bloc ≤ ~620 px sous le titre.
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  rowAt: [8, 46, 68],
  statAt: [25, 63, 85],
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Écarts : Homme-chien 1, homme-poule 3, chien-poule 2";
const domainAccent = COLORS.brand.primary; // Orange 100

// Labels et détails par rangée (correspondance voix → affichage)
const ROWS = [
  {
    label: "Homme–Chien",
    detail: "Val → Ile en 13ᵉ AA",
    counter: 1,
  },
  {
    label: "Homme–Poule",
    detail: "Leu → Gln (9ᵉ), Asn → Thr (12ᵉ), Val → Ile (13ᵉ)",
    counter: 3,
  },
  {
    label: "Chien–Poule",
    detail: "Leu → Gln (9ᵉ), Asn → Thr (12ᵉ)",
    counter: 2,
  },
] as const;

export const S12Formula2: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Biologie moléculaire — écarts"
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
            justifyContent: "flex-start",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            gap: SPACING.l,
            maxHeight: "620px",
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

          {/* 3 rangées compactes */}
          {ROWS.map((row, i) => (
            <div
              key={i}
              style={{
                display: "flex",
                alignItems: "center",
                justifyContent: "space-between",
                width: "100%",
                maxWidth: "800px",
                margin: `0 ${SPACING.s}px`,
              }}
            >
              <FadeSlide
                delay={BEATS.rowAt[i]}
                direction="up"
                distance={30}
                duration={DUR.micro}
              >
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.label,
                    color: COLORS.text.primary,
                  }}
                >
                  {row.label}
                </span>
              </FadeSlide>

              <CounterStat
                to={row.counter}
                domain="biology"
                delay={BEATS.statAt[i]}
              />

              <FadeSlide
                delay={BEATS.rowAt[i] + STAGGER}
                direction="up"
                distance={30}
                duration={DUR.micro}
              >
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.label - 2,
                    color: COLORS.text.muted,
                  }}
                >
                  {row.detail}
                </span>
              </FadeSlide>
            </div>
          ))}
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S12_FORMULA2_META = {
  id: "evolution-biologique-s12-formula2",
  durationInFrames: 180,
  component: S12Formula2 as unknown as React.FC<Record<string, unknown>>,
  description: "Différences moléculaires — 1 / 3 / 2 (6,0 s, fr, LTR compact)",
};