import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S03 — Carte des objectifs (objectives fr, LTR, 15 s / 450 images).
 *
 * Lecture visuelle (storyboard) : titre « Objectifs » en Playfair orange,
 * filet crème 2 px en dessous. Trois lignes Inter 44 crème, chacune précédée
 * d'une pastille carrée orange pleine. À droite, vignette crème encadrée d'un
 * filet orange : coupe de testicule. Fond navy opaque, sans dégradé ni halo.
 *
 * Mouvement : stagger 6 images entre les lignes, ease-out-expo ; vignette en
 * fondu 12 images ; coupes internes à 0 s, 5 s et 10 s (la ligne active est
 * pleine, les autres en retrait) ; les pastilles se remplissent en 6 images ;
 * sortie en fondu 8 images. Transitions : in = fade, out = fade.
 */

const LINES = [
  "Nommer les organes internes et externes",
  "Décrire le testicule : albuginée, lobules, tubules",
  "Distinguer Sertoli et Leydig",
] as const;

/** Cadence S03 — coupes alignées sur les trois phrases de la voix off (~5 s). */
const BEATS = {
  titleAt: 6,
  ruleAt: 18,
  ruleTrace: 14,
  vignetteAt: 10,
  vignetteFade: 12,
  lineStart: 34,
  stagger: 6,
  lineIn: 12,
  bulletFill: 6,
  cuts: [0, 150, 300],
  exitFade: 8,
} as const;

const LAYOUT = {
  ruleHeight: 2,
  bullet: 18,
  vignetteW: 520,
  vignetteH: 540,
  iconSize: 230,
} as const;

export const S03Objectives: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const ruleIn = interpolate(frame, [BEATS.ruleAt, BEATS.ruleAt + BEATS.ruleTrace], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const vignetteIn = interpolate(
    frame,
    [BEATS.vignetteAt, BEATS.vignetteAt + BEATS.vignetteFade],
    [0, 1],
    { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const active = frame >= BEATS.cuts[2] ? 2 : frame >= BEATS.cuts[1] ? 1 : 0;

  return (
    <AbsoluteFill>
      <SceneShell chapter={null} domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            gap: SPACING.xxl,
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
          }}
        >
          {/* Colonne gauche : titre + filet + lignes d'objectifs */}
          <div style={{ flex: 1, display: "flex", flexDirection: "column" }}>
            <AnimatedTitle
              title="Objectifs"
              align="left"
              size={TEXT_SIZES.title}
              color={COLORS.brand.primary}
              easing="expo"
              enterFrames={12}
              rise={16}
              underline={false}
              delay={BEATS.titleAt}
            />
            <div
              style={{
                height: LAYOUT.ruleHeight,
                width: 420,
                background: COLORS.text.secondary,
                transform: `scaleX(${ruleIn})`,
                transformOrigin: "left",
                marginTop: 18,
                marginBottom: 48,
              }}
            />
            <div style={{ display: "flex", flexDirection: "column", gap: 34 }}>
              {LINES.map((line, i) => {
                const start = BEATS.lineStart + i * BEATS.stagger;
                const t = interpolate(frame, [start, start + BEATS.lineIn], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                });
                const fill = interpolate(frame, [start, start + BEATS.bulletFill], [0.25, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                });
                const dim = i === active ? 1 : 0.58;
                return (
                  <div
                    key={line}
                    style={{
                      display: "flex",
                      alignItems: "center",
                      gap: 22,
                      opacity: t * dim,
                      transform: `translateX(${(1 - t) * -24}px)`,
                    }}
                  >
                    <div
                      style={{
                        width: LAYOUT.bullet,
                        height: LAYOUT.bullet,
                        flexShrink: 0,
                        background: COLORS.brand.primary,
                        opacity: fill,
                        transform: `scale(${0.5 + 0.5 * fill})`,
                      }}
                    />
                    <span
                      style={{
                        fontFamily: FONTS.body,
                        fontSize: TEXT_SIZES.subtitle,
                        fontWeight: i === active ? 600 : 500,
                        color: COLORS.text.secondary,
                        lineHeight: 1.35,
                      }}
                    >
                      {line}
                    </span>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Colonne droite : vignette coupe de testicule */}
          <div
            style={{
              width: LAYOUT.vignetteW,
              height: LAYOUT.vignetteH,
              flexShrink: 0,
              background: COLORS.text.secondary,
              border: `3px solid ${COLORS.brand.primary}`,
              borderRadius: 18,
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              opacity: vignetteIn,
              transform: `translateY(${(1 - vignetteIn) * 20}px)`,
            }}
          >
            <Icon name="testis" size={LAYOUT.iconSize} color={COLORS.panel.fill} delay={0} />
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />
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

export const S03_OBJECTIVES_META = {
  id: "appareil-reproducteur-homme-s03-objectives",
  durationInFrames: 450,
  component: S03Objectives as unknown as React.FC<Record<string, unknown>>,
  description: "Carte des objectifs — objectives (15 s)",
};
