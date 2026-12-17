import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S16 — Process : « Déploiement sur LMS » (fr, LTR, 5,0 s / 150 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * trois plateformes « Moodle / Google Classroom / Teams » (ChipRow,
 * stagger 6) + icône globe (remplacement de « lms » absente du kiosque —
 * écart noté). Puces Orange 100, texte crème sur Navy 100.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   plateformes : apparition séquentielle stagger 6 (frames 12, 18, 24) ;
 *   sortie : fondu frames 142→150.
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  chipsAt: 12,
  exitFade: DUR.micro, // 8 images
} as const;

export const S16Process: React.FC = () => {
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
            title="LMS : Moodle • Google Classroom • Teams"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Icône plateforme (remplacement de « lms » absente du kiosque) */}
          <Icon
            name="globe"
            size={44}
            color={domainColor("biology")}
            static
          />

          {/* Trois plateformes LMS, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["Moodle", "Teams", "Google Classroom"]}
            domain="biology"
            delay={BEATS.chipsAt} delays={[82, 99, 113]} dir="ltr"
            align="center"
            size={TEXT_SIZES.label}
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

export const S16_PROCESS_META = {
  id: "creation-cours-en-ligne-s16-process7",
  durationInFrames: 165,
  component: S16Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Déploiement sur LMS (5.0 s, fr, LTR)",
};
