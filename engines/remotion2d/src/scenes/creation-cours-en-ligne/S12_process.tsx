import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S12 — Process : « Accessibilité numérique WCAG 2.1 » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * quatre pastilles « Percevable / Utilisable / Compréhensible / Robuste »
 * (ChipRow, stagger 6) + icône check-circle (remplacement de « check »
 * absente du kiosque — écart noté). Pastilles Orange 100, texte Navy 100,
 * contraste ≥ 4,5. Aucun dégradé décoratif.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   pastilles : apparition séquentielle stagger 6 (frames 12, 18, 24, 30) ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  chipsAt: 12,
  exitFade: DUR.micro, // 8 images
} as const;

export const S12Process: React.FC = () => {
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
          {/* Titre — Playfair 72 blanc, centré (6 mots ≤ 12) */}
          <AnimatedTitle
            title="Accessibilité : WCAG 2.1, percevable et robuste"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Icône vérification (remplacement de « check » absente du kiosque) */}
          <Icon
            name="check-circle"
            size={44}
            color={domainColor("biology")}
            static
          />

          {/* Quatre pastilles WCAG 2.1, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["Percevable", "Utilisable", "Compréhensible", "Robuste"]}
            domain="biology"
            delay={BEATS.chipsAt} delays={[101, 125, 149, 165]} dir="ltr"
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

export const S12_PROCESS_META = {
  id: "creation-cours-en-ligne-s12-process3",
  durationInFrames: 180,
  component: S12Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Accessibilité numérique WCAG 2.1 (6.0 s, fr, LTR)",
};
