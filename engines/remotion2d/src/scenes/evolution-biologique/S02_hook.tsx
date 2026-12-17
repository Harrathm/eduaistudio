import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { BadgePanel } from "../../components/BadgePanel";
import { KineticTitle } from "../../components/KineticTitle";
import { Characters } from "../../components/Characters";
import { ChatBubbles } from "../../components/ChatBubbles";
import { LowerThird } from "../../components/LowerThird";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S02 — Accroche « ancêtre commun » (fr, LTR, 6,0 s / 180 images à 30 fps).
 *
 * Lecture visuelle (fiche approuvée, charte 2026 anti-slop v3.8) :
 *   Badge « Programme Officiel Tunisien » (Navy 85, filet Orange 30,
 *   fanion Orange 100 ≤ 2 %) en tête de colonne → question de l'élève en
 *   blanc 72 px soulignée Orange 100 → duo enseignante-élève en cluster
 *   latéral → bulle de réponse du tuteur IA → chiffre clé Orange 60.
 * Aucun halo, aucune pulsation, easing unique ease-out-expo.
 *
 * Animation (toutes durées en images depuis theme.ts) :
 *   badge      : entrée 0 → 8
 *   question   : cascade KineticTitle 10 → 46 (écart 6)
 *   personnages: entrée 22 → 30 (stagger 8)
 *   bulle IA   : entrée 34 → 42
 *   chiffre clé: entrée 46 → 54
 *   sortie     : fondu 172 → 180 (transitions.out = fade)
 */
const BEATS = {
  fadeIn: DUR.micro,      // 8 images
  badgeAt: 0,
  questionAt: 10,
  charactersAt: 22,
  bubbleAt: 34,
  keyNumberAt: 46,
  exitAt: 172,
  exitFade: DUR.micro,    // 8 images
} as const;

const QUESTION = "L'homme, le chien, la poule : ancêtre commun ?";

export const S02Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const domainAccent = domainColor("biology"); // Orange 100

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
          {/* Badge en tête de colonne */}
          <BadgePanel
            title="Programme Officiel Tunisien"
            subtitle="4ème Sciences Expérimentales — SVT"
            domain="biology"
            delay={BEATS.badgeAt}
            dir="ltr"
          />

          {/* Question de l'élève — KineticTitle en cascade */}
          <KineticTitle
            title={QUESTION}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.questionAt}
            wordStagger={STAGGER}
            underline
          />

          {/* Cluster latéral : duo enseignante-élève + bulle IA */}
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "flex-end",
              gap: SPACING.m,
            }}
          >
            <Characters
              delay={BEATS.charactersAt}
              stagger={STAGGER}
              size={100}
              style={{ alignSelf: "flex-end" }}
            />
            <ChatBubbles
              text="Ancêtre commun ?"
              delay={BEATS.bubbleAt}
              domain="biology"
              maxWidth={260}
              style={{ alignSelf: "flex-end", marginTop: 8 }}
            />
          </div>

          {/* Chiffre clé — 3 espèces nommées dans la question */}
          <div
            style={{
              fontFamily: FONTS.heading,
              fontSize: 56,
              fontWeight: 800,
              color: domainAccent,
              opacity: interpolate(frame - BEATS.keyNumberAt, [0, DUR.micro], [0, 1], {
                easing: EASING,
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
              }),
              transform: `translateY(${interpolate(frame - BEATS.keyNumberAt, [0, DUR.micro], [12, 0])}px)`,
            }}
          >
            3
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />

      {/* transitions.out = fade sur les 8 dernières images (auto-positionnée par TransitionStack) */}
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S02_HOOK_META = {
  id: "evolution-biologique-s02-hook",
  durationInFrames: 180,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Accroche — ancêtre commun (6,0 s, fr, LTR)",
};
