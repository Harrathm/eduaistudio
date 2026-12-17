import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { LowerThird } from "../../components/LowerThird";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S15 — Process : « Évaluation formative pendant le cours » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle : fond Navy 100 plat + LowerThird centré avec titre
 * « Évaluation formative : retour et progrès » et sous-titre
 * « Un retour pendant le cours pour faire progresser l'apprenant », puce
 * Orange 100 + texte Navy 100 via l'icône check-circle (remplacement de « check »
 * absente du kiosque — écart noté).
 *
 * Animation (fondu enchaîné 8 images, pas de rebond) :
 *   carte : apparition frames 2→10 ;
 *   sortie : fondu frames 142→150.
 * La mise en évidence orange du mot « pendant » à la voix n'est pas portée
 * par LowerThird (pas de prop de surlignage partiel) — écart noté.
 */
const BEATS = {
  cardAt: 2,
  cardFade: DUR.micro, // 8 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S15Process: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const cardIn = interpolate(frame, [BEATS.cardAt, BEATS.cardAt + BEATS.cardFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter={null}
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
            gap: SPACING.m,
          }}
        >
          {/* Carte évaluation formative — LowerThird, côté gauche (LTR) */}
          <LowerThird
            title="Évaluation formative : retour et progrès"
            subtitle="Un retour pendant le cours pour faire progresser l'apprenant"
            icon="check-circle"
            domain="biology"
            side="left"
            delay={BEATS.cardAt}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S15_PROCESS_META = {
  id: "creation-cours-en-ligne-s15-process6",
  durationInFrames: 150,
  component: S15Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Évaluation formative pendant le cours (5.0 s, fr, LTR)",
};
