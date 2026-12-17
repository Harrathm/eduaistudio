import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { SmartArrow } from "../../components/SmartArrow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S02 — L'énigme : un organe hors du corps (hook fr, LTR, 11,5 s / 345 images).
 *
 * Lecture visuelle (storyboard) : écran navy opaque. À gauche, trois panneaux
 * navy clair #1A2E4A à filet orange s'empilent (« 2 testicules »,
 * « 4 voies spermatiques », « 3 glandes annexes »), chiffre orange 60, libellé
 * Inter 44 crème. À droite, pictogramme testis crème dans un anneau orange
 * fin. La question « Que produit chaque pièce ? » occupe le centre-droit en
 * Playfair 72 orange. Les blocs sont reliés au pictogramme par des traits fins
 * pointant vers la droite (sens LTR).
 *
 * Mouvement : pictogramme d'abord (10 images), panneaux en stagger 6, question
 * montée de 24 px en 12 images ; coupe interne à 4 s (zoom 105 % sur le
 * pictogramme) ; à 8 s les chiffres passent en gras et les filets orange
 * s'épaississent. Ease-out-expo, aucun rebond, aucun halo.
 * Transitions : in = fade, out = none.
 */

const PANELS = [
  { n: "2", label: "testicules" },
  { n: "4", label: "voies spermatiques" },
  { n: "3", label: "glandes annexes" },
] as const;

/** Cadence S02 — reprise du storyboard (stagger 6, zoom ≤ 110 %). */
const BEATS = {
  iconIn: 10,
  panelStart: 12,
  stagger: 6,
  panelIn: 12,
  arrowLag: 8,
  questionAt: 46,
  zoomAt: 120,
  zoomFrames: 14,
  boldAt: 240,
  boldFrames: 12,
} as const;

const LAYOUT = {
  panelWidth: 680,
  arrowLength: 150,
  ringSize: 290,
  iconSize: 150,
  numberSize: 60,
} as const;

export const S02Hook: React.FC = () => {
  const frame = useCurrentFrame();

  const iconIn = interpolate(frame, [0, BEATS.iconIn], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const ringZoom = interpolate(frame, [BEATS.zoomAt, BEATS.zoomAt + BEATS.zoomFrames], [1, 1.05], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const borderW = interpolate(frame, [BEATS.boldAt, BEATS.boldAt + BEATS.boldFrames], [3, 5], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const numWeight = Math.round(
    interpolate(frame, [BEATS.boldAt, BEATS.boldAt + BEATS.boldFrames], [600, 800], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    }),
  );

  return (
    <AbsoluteFill>
      <SceneShell chapter={null} domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            gap: SPACING.xl,
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
          }}
        >
          {/* Colonne gauche : les trois blocs comptés + traits vers le pictogramme */}
          <div style={{ display: "flex", flexDirection: "column", gap: 26, width: LAYOUT.panelWidth }}>
            {PANELS.map((p, i) => {
              const start = BEATS.panelStart + i * BEATS.stagger;
              const t = interpolate(frame, [start, start + BEATS.panelIn], [0, 1], {
                easing: EASING,
                extrapolateLeft: "clamp",
                extrapolateRight: "clamp",
              });
              return (
                <div
                  key={p.label}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: 22,
                    opacity: t,
                    transform: `translateX(${(1 - t) * -28}px)`,
                  }}
                >
                  <div
                    style={{
                      flex: 1,
                      display: "flex",
                      alignItems: "baseline",
                      gap: 18,
                      background: COLORS.panel.fill,
                      border: `${borderW}px solid ${COLORS.brand.primary}`,
                      borderRadius: 18,
                      padding: "24px 32px",
                    }}
                  >
                    <span
                      style={{
                        fontFamily: FONTS.body,
                        fontSize: LAYOUT.numberSize,
                        fontWeight: numWeight,
                        color: COLORS.brand.primary,
                        lineHeight: 1,
                      }}
                    >
                      {p.n}
                    </span>
                    <span
                      style={{
                        fontFamily: FONTS.body,
                        fontSize: TEXT_SIZES.subtitle,
                        fontWeight: 500,
                        color: COLORS.text.secondary,
                      }}
                    >
                      {p.label}
                    </span>
                  </div>
                  <SmartArrow
                    direction="right"
                    length={LAYOUT.arrowLength}
                    thickness={3}
                    delay={start + BEATS.arrowLag}
                  />
                </div>
              );
            })}
          </div>

          {/* Colonne droite : pictogramme en anneau + question */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "flex-start", gap: 44, flex: 1 }}>
            <div
              style={{
                width: LAYOUT.ringSize,
                height: LAYOUT.ringSize,
                borderRadius: "50%",
                border: `3px solid ${COLORS.brand.primary}`,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                opacity: iconIn,
                transform: `scale(${ringZoom * (0.92 + 0.08 * iconIn)})`,
              }}
            >
              <Icon name="testis" size={LAYOUT.iconSize} color={COLORS.text.secondary} delay={0} />
            </div>
            <div style={{ maxWidth: 780 }}>
              <AnimatedTitle
                title="Que produit chaque pièce ?"
                align="left"
                size={TEXT_SIZES.title}
                color={COLORS.brand.primary}
                easing="expo"
                enterFrames={12}
                rise={24}
                underline={false}
                delay={BEATS.questionAt}
              />
            </div>
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade ; out = none */}
      <TransitionStack kind="fade" direction="in" duration={8} />
    </AbsoluteFill>
  );
};

export const S02_HOOK_META = {
  // id définitif préfixé par le slug (le générateur écrit « S02_hook », interdit par Remotion)
  id: "appareil-reproducteur-homme-s02-hook",
  durationInFrames: 345,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "L'énigme : un organe hors du corps — hook (11,5 s)",
};
