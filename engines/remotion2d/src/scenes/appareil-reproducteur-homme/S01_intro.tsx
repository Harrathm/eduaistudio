import React from "react";
import {
  AbsoluteFill,
  Img,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { HexLattice } from "../../components/HexLattice";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S01 — Générique et titre du cours « Structure de l'appareil reproducteur de
 * l'homme » (fr, LTR, 9,5 s / 285 images).
 *
 * Lecture visuelle : Navy 100 à plat + trame hexagonale discrète (≤ 15 %) qui
 * s'efface en 18 images → logotype officiel EDUAI Learning posé en haut à
 * gauche (PNG de la chaîne, jamais reconstruit) → filet Orange 100 3 px tracé
 * de gauche à droite → titre Playfair 72 crème aligné à gauche, monté de 24 px
 * → puce de niveau en bas à droite. Aucun halo, aucune ombre, aucun dégradé,
 * aucune pulsation (charte 2026 · anti-slop v3.8).
 */

/** Cadence du générique S01 — reprise mot pour mot du storyboard (≤ 72 images). */
const BEATS = {
  /** logotype : fondu de 8 images */
  logoAt: 2,
  logoFade: DUR.micro,
  /** filet : tracé de 14 images, dès la pose du logotype */
  ruleAt: 12,
  ruleTrace: 14,
  /** titre : montée de 24 px en 10 images, à la fin du tracé */
  titleAt: 26,
  titleRise: 10,
  titleRisePx: 24,
  /** puce : +8 images après le titre */
  chipAt: 34,
  chipFade: DUR.micro,
  /** trame hexagonale effacée en 18 images */
  latticeOut: 18,
  /** sortie en fondu de 8 images */
  exitFade: DUR.micro,
} as const;

/** Mesures de mise en page (px) — la charte fixe les tailles de texte, pas les blancs. */
const LAYOUT = {
  logoHeight: 118,
  ruleHeight: 3,
  ruleWidth: 238,
  titleMaxWidth: 1040,
  chipIcon: 30,
} as const;

/** Trame hexagonale : discrétion 8 % (design v2) — plafond charte 15 %. */
const LATTICE = { radius: 46, opacity: 0.08 } as const;

export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const logoIn = interpolate(frame, [BEATS.logoAt, BEATS.logoAt + BEATS.logoFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const ruleIn = interpolate(frame, [BEATS.ruleAt, BEATS.ruleAt + BEATS.ruleTrace], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const chipIn = interpolate(frame, [BEATS.chipAt, BEATS.chipAt + BEATS.chipFade], [0, 1], {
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
            radius={LATTICE.radius}
            maxOpacity={LATTICE.opacity}
            fadeInAt={0}
            fadeOutAt={BEATS.logoAt + BEATS.logoFade}
            fadeOutFrames={BEATS.latticeOut}
          />
        }
      >
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            flexDirection: "column",
            // le containing block absolu inclut le padding de SceneShell :
            // on rétablit les marges de sécurité de la charte ici
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
          }}
        >
          {/* Logotype officiel + filet Orange 100 */}
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "flex-start",
              gap: SPACING.s,
            }}
          >
            <Img
              src={staticFile("assets/brand/logo-white.png")}
              alt="EDUAI Learning"
              style={{
                height: LAYOUT.logoHeight,
                width: "auto",
                display: "block",
                opacity: logoIn,
              }}
            />
            <div
              style={{
                height: LAYOUT.ruleHeight,
                width: LAYOUT.ruleWidth,
                background: COLORS.brand.primary,
                transform: `scaleX(${ruleIn})`,
                transformOrigin: "left",
                opacity: logoIn,
              }}
            />
          </div>

          {/* Titre du cours — Playfair 72 crème, aligné à gauche (LTR) */}
          <div style={{ flex: 1, display: "flex", alignItems: "center", paddingBottom: SPACING.xl }}>
            <div style={{ maxWidth: LAYOUT.titleMaxWidth }}>
              <AnimatedTitle
                title="Structure de l'appareil reproducteur de l'homme"
                align="left"
                size={TEXT_SIZES.title}
                color={COLORS.text.secondary}
                easing="expo"
                enterFrames={BEATS.titleRise}
                rise={BEATS.titleRisePx}
                underline={false}
                delay={BEATS.titleAt}
              />
            </div>
          </div>

          {/* Puce de niveau — Inter 30 crème, bas-droite */}
          <div
            style={{
              alignSelf: "flex-end",
              display: "inline-flex",
              alignItems: "center",
              gap: SPACING.s - 4,
              padding: `${SPACING.xs + 2}px ${SPACING.m}px`,
              background: COLORS.panel.fill,
              border: `1.5px solid ${COLORS.panel.border}`,
              borderRadius: RADIUS.pill,
              opacity: chipIn,
              transform: `translateY(${(1 - chipIn) * 12}px)`,
            }}
          >
            <Icon name="graduation-cap" size={LAYOUT.chipIcon} color={COLORS.brand.primary} static />
            <span
              style={{
                fontFamily: FONTS.body,
                fontWeight: 600,
                fontSize: TEXT_SIZES.caption,
                color: COLORS.text.secondary,
                whiteSpace: "nowrap",
              }}
            >
              4e année secondaire — Sciences expérimentales
            </span>
          </div>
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
  // Remotion n'accepte que [a-zA-Z0-9-] et l'id doit être unique dans le studio :
  // le générateur écrit « S01_intro » (underscore interdit + collision avec les
  // autres leçons) → id définitif préfixé par le slug de la leçon.
  id: "appareil-reproducteur-homme-s01-intro",
  durationInFrames: 285,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Générique de marque et titre du cours — intro (9,5 s)",
};
