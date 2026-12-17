import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S09 — Concept : « Les cinq phases du modèle ADDIE » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * cinq nœuds horizontaux « Analyse / Conception / Développement / Mise en œuvre /
 * Évaluation » reliés par flèches SmartArrow vers la droite (LTR), nœud courant
 * en surbrillance Orange 100 séquentielle.
 * Panneau opaque, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond, stagger 6) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   nœuds et flèches apparaissent séquentiellement (nœud i puis flèche i→i+1) ;
 *   sortie : fondu frames 172→180.
 */
const PHASES = ["Analyse", "Conception", "Développement", "Mise en œuvre", "Évaluation"] as const;

const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  node0At: 70,
  nodeStep: 14, // écart entre nœuds consécutifs
  arrowLag: 8, // flèche après son nœud
  exitFade: DUR.micro, // 8 images
} as const;

const nodeOpacity = (frame: number, at: number) =>
  interpolate(frame, [at, at + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S09Concept: React.FC = () => {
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
          {/* Titre — Playfair 72 blanc, centré (6 mots ≤ 12) */}
          <AnimatedTitle
            title="ADDIE : les 5 phases de l'ingénierie"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Flux ADDIE : nœuds + flèches vers la droite (LTR) */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.s,
              flexWrap: "wrap",
              justifyContent: "center",
              opacity: titleIn,
            }}
          >
            {PHASES.map((phase, i) => {
              const at = BEATS.node0At + i * BEATS.nodeStep;
              return (
                <React.Fragment key={phase}>
                  {/* Nœud */}
                  <div
                    style={{
                      display: "flex",
                      flexDirection: "column",
                      alignItems: "center",
                      opacity: nodeOpacity(frame, at),
                      transform: `translateY(${(1 - nodeOpacity(frame, at)) * 12}px)`,
                    }}
                  >
                    <div
                      style={{
                        width: 40,
                        height: 40,
                        borderRadius: "50%",
                        background: COLORS.brand.primary,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        color: COLORS.bg.deep,
                        fontWeight: 800,
                        fontFamily: FONTS.body,
                        fontSize: TEXT_SIZES.chip,
                      }}
                    >
                      {i + 1}
                    </div>
                    <span
                      style={{
                        color: COLORS.text.secondary,
                        fontSize: TEXT_SIZES.caption,
                        marginTop: SPACING.xs,
                        textAlign: "center",
                      }}
                    >
                      {phase}
                    </span>
                  </div>

                  {/* Flèche vers le nœud suivant (sauf après le dernier) */}
                  {i < PHASES.length - 1 && (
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

export const S09_CONCEPT_META = {
  id: "creation-cours-en-ligne-s09-concept5",
  durationInFrames: 180,
  component: S09Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Concept : Les cinq phases du modèle ADDIE (6.0 s, fr, LTR)",
};
