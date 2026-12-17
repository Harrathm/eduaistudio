import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S14 — Process : « Tutorat : forums, retour, suivi » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * trois bulles « Forums / Retour personnalisé / Suivi de l'engagement »
 * reliées par flèches SmartArrow vers la droite (LTR), icône livre ouvert
 * (remplacement de « users » absente du kiosque — écart noté).
 * Panneau opaque, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond, stagger 6) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   bulles et flèches apparaissent séquentiellement de gauche à droite ;
 *   sortie : fondu frames 172→180.
 */
const BUBBLES = ["Forums", "Retour personnalisé", "Suivi de l'engagement"] as const;

const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  bubble0At: 70,
  bubbleStep: 14,
  arrowLag: 8,
  exitFade: DUR.micro, // 8 images
} as const;

const bubbleOpacity = (frame: number, at: number) =>
  interpolate(frame, [at, at + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S14Process: React.FC = () => {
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
            gap: SPACING.l,
          }}
        >
          {/* Titre — Playfair 72 blanc, centré (4 mots ≤ 12) */}
          <AnimatedTitle
            title="Tutorat : forums, retour, suivi"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Trois bulles de tutorat + flèches vers la droite (LTR) */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.m,
              flexWrap: "wrap",
              justifyContent: "center",
              opacity: titleIn,
            }}
          >
            {BUBBLES.map((bubble, i) => {
              const at = BEATS.bubble0At + i * BEATS.bubbleStep;
              return (
                <React.Fragment key={bubble}>
                  <div
                    style={{
                      display: "flex",
                      flexDirection: "column",
                      alignItems: "center",
                      gap: SPACING.s,
                      padding: `${SPACING.s}px ${SPACING.m}px`,
                      background: COLORS.bg.surface,
                      border: `1.5px solid ${COLORS.panel.border}`,
                      borderRadius: RADIUS.m,
                      opacity: bubbleOpacity(frame, at),
                      transform: `translateY(${(1 - bubbleOpacity(frame, at)) * 12}px)`,
                    }}
                  >
                    <span
                      style={{
                        color: COLORS.text.secondary,
                        fontSize: TEXT_SIZES.label,
                        fontWeight: 600,
                        fontFamily: FONTS.body,
                        textAlign: "center",
                      }}
                    >
                      {bubble}
                    </span>
                  </div>
                  {i < BUBBLES.length - 1 && (
                    <SmartArrow
                      direction="right"
                      length={110}
                      color={COLORS.brand.primary}
                      delay={at + BEATS.arrowLag}
                    />
                  )}
                </React.Fragment>
              );
            })}
            {/* Icône tuteur (remplacement de « users » absente du kiosque) */}
            <Icon
              name="book-open"
              size={44}
              color={domainColor("biology")}
              style={{ marginLeft: SPACING.s, opacity: titleIn }}
              static
            />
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

export const S14_PROCESS_META = {
  id: "creation-cours-en-ligne-s14-process5",
  durationInFrames: 180,
  component: S14Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Tutorat : forums, retour, suivi (6.0 s, fr, LTR)",
};
