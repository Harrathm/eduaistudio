import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { CTAPill } from "../../components/CTAPill";
import { FooterBand } from "../../components/FooterBand";
import { Mascot } from "../../components/Mascot";
import { ChatBubbles } from "../../components/ChatBubbles";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S19 — Conclusion « appel à l'action » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Pastille CTA Orange 100 « Abonnez-vous » texte Navy 100 en bas à droite ;
 *   bandeau calligraphié « علوم الحياة والأرض » en bas centre ;
 *   mascotte ronde Navy 100 en bas à gauche.
 *
 * Animation (images, theme.ts) :
 *   CTAPill apparaît avec delay explicite ;
 *   FooterBand et Mascot apparaissent en même temps que le fade out de la scène ;
 *   fondu propre et arrêt net sur l'écran de fin.
 */
const BEATS = {
  fadeIn: DUR.micro,
  ctaAt: 20,
  footerAt: 120,
  mascotAt: 120,
  exitAt: 140,
  exitFade: DUR.micro,
} as const;

const TITLE = "Conclusion — appel à l'action";

export const S19CTA: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Appel à l'action"
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
        texture={
          <HexLattice
            maxOpacity={0.08}
            fadeInAt={0}
            fadeInFrames={DUR.micro}
            fadeOutAt={130}
            fadeOutFrames={DUR.micro}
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
          {/* ChatBubbles CTA */}
          <ChatBubbles
            text="Abonnez-vous à EDUAI Learning"
            delay={BEATS.ctaAt}
            domain="biology"
            maxWidth={260}
            style={{ color: COLORS.text.onBrand }}
          />

          {/* FooterBand calligraphié */}
          <FooterBand
          delay={BEATS.footerAt}
        />

        {/* Mascot */}
        <Mascot
          delay={BEATS.mascotAt}
        />
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S19_CTA_META = {
  id: "evolution-biologique-s19-outro2",
  durationInFrames: 150,
  component: S19CTA as unknown as React.FC<Record<string, unknown>>,
  description: "Conclusion — appel à l'action (5,0 s, fr, LTR)",
};