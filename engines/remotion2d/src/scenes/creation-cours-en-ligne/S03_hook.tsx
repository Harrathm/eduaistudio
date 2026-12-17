import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S03 — Hook : « Promesse : l'ingénierie pédagogique » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + icône cible (remplacement de la boussole
 * « compass » absente du kiosque assets/icons — voir écart) + titre Playfair blanc
 * + puces mot-clé par mot-clé (ChipRow, stagger 6). Panneau opaque, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond, LTR) :
 *   icône + titre : fondu 8 images (frames 2→10) ;
 *   puces ChipRow : apparition séquentielle stagger 6 images à partir de la frame 10 ;
 *   sortie : fondu sur les 8 dernières images (frames 172→180).
 */
const BEATS = {
  headAt: 2,
  headFade: DUR.micro, // 8 images
  chipsAt: 10, // après la pose du titre
  exitFade: DUR.micro, // 8 images (transitions.out = fade)
} as const;

export const S03Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const headIn = interpolate(frame, [BEATS.headAt, BEATS.headAt + BEATS.headFade], [0, 1], {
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
          {/* Icône cible (remplacement « boussole » absente du kiosque) */}
          <Icon
            name="target"
            size={64}
            color={domainColor("biology")}
            style={{
              opacity: headIn,
              transform: `translateY(${interpolate(headIn, [0, 1], [12, 0])}px)`,
            }}
          />

          {/* Titre — Playfair blanc, centré (≤ 12 mots) */}
          <AnimatedTitle
            title="Ingénierie pédagogique = parcours structuré"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.headFade}
            rise={0}
            underline={false}
            delay={BEATS.headAt}
          />

          {/* Puces mot-clé par mot-clé, stagger 6 images (intégré à ChipRow) */}
          <ChipRow
            chips={["Ingénierie", "pédagogique", "parcours", "structuré"]}
            domain="biology"
            delay={BEATS.chipsAt}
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

export const S03_HOOK_META = {
  id: "creation-cours-en-ligne-s03-hook2",
  durationInFrames: 180,
  component: S03Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Hook : Promesse ingénierie pédagogique (6.0 s, fr, LTR)",
};
