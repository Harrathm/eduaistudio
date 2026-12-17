import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { ComparisonSplit } from "../../components/ComparisonSplit";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S06 — Concept : « Synchrone vs asynchrone » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * ComparisonSplit deux colonnes : gauche « Synchrone » (icône horloge),
 * droite « Asynchrone » (icône calendrier), flèche Orange 100 entre les deux.
 * Panneaux opaques, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   ComparisonSplit : colonnes gauche puis droite, décalage 6 images ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  splitAt: 10,
  asynchroneAt: 93,
  exitFade: DUR.micro, // 8 images
} as const;

export const S06Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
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
          {/* Titre — Playfair 72 blanc, centré (5 mots ≤ 12) */}
          <AnimatedTitle
            title="Synchrone / asynchrone : deux modalités"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Comparaison binaire — icônes existantes du kiosque */}
          <ComparisonSplit
            a={{
              title: "Synchrone",
              points: ["Enseignant et apprenants ensemble, en direct"],
              icon: <Icon name="clock" size={34} color={domainColor("biology")} static />,
              domain: "biology",
            }}
            b={{
              title: "Asynchrone",
              points: ["Chacun avance à son rythme, différé"],
              icon: <Icon name="layers" size={34} color={domainColor("biology")} static />,
              domain: "biology",
            }}
            vsLabel="Modalités"
            delay={BEATS.splitAt} delayB={BEATS.asynchroneAt} dir="ltr"
          />

          {/* Icônes d'appui (horloge / calendrier) */}
          <div
            style={{
              display: "flex",
              gap: SPACING.l,
              marginTop: SPACING.s,
              opacity: interpolate(titleIn, [0, 0.5], [0, 1]),
            }}
          >
            <Icon name="clock" size={40} color={domainColor("biology")} static />
            <Icon name="layers" size={40} color={domainColor("biology")} static />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S06_CONCEPT_META = {
  id: "creation-cours-en-ligne-s06-concept2",
  durationInFrames: 180,
  component: S06Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Concept : Synchrone vs asynchrone (6.0 s, fr, LTR)",
};
