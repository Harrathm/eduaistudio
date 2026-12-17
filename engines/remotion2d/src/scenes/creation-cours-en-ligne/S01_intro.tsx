import React from "react";
import { AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { HexLattice } from "../../components/HexLattice";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S01 — Générique d'ouverture « Création de cours en ligne » (fr, LTR, 3,0 s / 90 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   fond Navy 100 plat + trame hexagonale discrète (≤ 15 %) qui s'estompe
 *   → logotype officiel EDUAI Learning centré (PNG de la chaîne, jamais reconstruit)
 *   → titre « Création de cours en ligne », Playfair Display blanc 72 px, centré.
 *   Aucun halo, aucune ombre, aucun dégradé décoratif, pas de rebond, panneau opaque.
 *
 * Animation (ease-out-expo, charte v3.8 anti-slop) :
 *   logotype : fondu 8 images (frames 2→10) ;
 *   titre : fondu croisé 8 images (frames 10→18) ;
 *   sortie : fondu sur les 8 dernières images (frames 82→90).
 *   L'icône graduation-cap n'est pas ajoutée séparément : la coiffe de diplômé
 *   fait déjà partie du logotype officiel (éviter le doublon).
 */
const BEATS = {
  logoAt: 2,
  logoFade: DUR.micro, // 8 images
  titleAt: 10, // prend le relais dès que le logotype est posé
  titleFade: DUR.micro, // 8 images (fondu croisé)
  latticeOut: 18, // trame effacée en 18 images après l'apparition du titre
  exitFade: DUR.micro, // 8 images (transitions.out = fade)
} as const;

const LOGO_HEIGHT = 120;

export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const logoIn = interpolate(frame, [BEATS.logoAt, BEATS.logoAt + BEATS.logoFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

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
        texture={
          <HexLattice
            maxOpacity={0.08}
            fadeInAt={0}
            fadeInFrames={DUR.micro}
            fadeOutAt={BEATS.titleAt + BEATS.titleFade}
            fadeOutFrames={BEATS.latticeOut}
          />
        }
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
          }}
        >
          {/* Logotype officiel centré — blanc sur Navy (monochrome.onDark) */}
          <Img
            src={staticFile("assets/brand/logo-white.png")}
            alt="EDUAI Learning"
            style={{
              height: LOGO_HEIGHT,
              width: "auto",
              display: "block",
              opacity: logoIn,
            }}
          />
          {/* Titre du cours — Playfair 72 blanc, centré, pas de ligne décorative */}
          <AnimatedTitle
            title="Création de cours en ligne"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <Sequence
        from={durationInFrames - BEATS.exitFade}
        durationInFrames={BEATS.exitFade}
        layout="none"
        name="Sortie — fondu"
      >
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S01_INTRO_META = {
  // Identifiant préfixé par le slug de la leçon (contournement du bug générateur :
  // « S01_intro » contient un underscore interdit par Remotion et entre en collision
  // avec les autres leçons).
  id: "creation-cours-en-ligne-s01-intro",
  durationInFrames: 90,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Générique d'ouverture — Création de cours en ligne (3.0 s, fr, LTR)",
};
