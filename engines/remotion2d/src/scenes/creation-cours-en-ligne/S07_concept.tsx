import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S07 — Concept : « L'enseignant devient concepteur » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * trois nœuds numérotés « 1 Analyse / 2 Conception / 3 Production » reliés par
 * deux flèches SmartArrow vers la droite (LTR), nœud orange par notion.
 * Panneau opaque, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   nœud 1 : frames 10→18 ; flèche 1→2 : frames 20→34 ;
 *   nœud 2 : frames 36→44 ; flèche 2→3 : frames 46→60 ;
 *   nœud 3 : frames 62→70 ;
 *   sortie : fondu frames 172→180.
 */
const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  node1At: 92,
  arrow1At: 99,
  node2At: 106,
  arrow2At: 120,
  node3At: 133,
  exitFade: DUR.micro, // 8 images
} as const;

const nodeOpacity = (frame: number, at: number) =>
  interpolate(frame, [at, at + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S07Concept: React.FC = () => {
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
          {/* Titre — Playfair 72 blanc, centré (5 mots ≤ 12) */}
          <AnimatedTitle
            title="L'enseignant = concepteur de cours"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Flux séquentiel : nœuds + flèches vers la droite (LTR) */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.s,
              opacity: titleIn,
            }}
          >
            {/* Nœud 1 */}
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                opacity: nodeOpacity(frame, BEATS.node1At),
                transform: `translateY(${(1 - nodeOpacity(frame, BEATS.node1At)) * 12}px)`,
              }}
            >
              <div
                style={{
                  width: 44,
                  height: 44,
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
                1
              </div>
              <span style={{ color: COLORS.text.secondary, fontSize: TEXT_SIZES.caption, marginTop: SPACING.xs }}>
                Analyse
              </span>
            </div>

            <SmartArrow direction="right" length={130} color={COLORS.brand.primary} delay={BEATS.arrow1At} />

            {/* Nœud 2 */}
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                opacity: nodeOpacity(frame, BEATS.node2At),
                transform: `translateY(${(1 - nodeOpacity(frame, BEATS.node2At)) * 12}px)`,
              }}
            >
              <div
                style={{
                  width: 44,
                  height: 44,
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
                2
              </div>
              <span style={{ color: COLORS.text.secondary, fontSize: TEXT_SIZES.caption, marginTop: SPACING.xs }}>
                Conception
              </span>
            </div>

            <SmartArrow direction="right" length={130} color={COLORS.brand.primary} delay={BEATS.arrow2At} />

            {/* Nœud 3 */}
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                opacity: nodeOpacity(frame, BEATS.node3At),
                transform: `translateY(${(1 - nodeOpacity(frame, BEATS.node3At)) * 12}px)`,
              }}
            >
              <div
                style={{
                  width: 44,
                  height: 44,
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
                3
              </div>
              <span style={{ color: COLORS.text.secondary, fontSize: TEXT_SIZES.caption, marginTop: SPACING.xs }}>
                Production
              </span>
            </div>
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

export const S07_CONCEPT_META = {
  id: "creation-cours-en-ligne-s07-concept3",
  durationInFrames: 180,
  component: S07Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Concept : L'enseignant devient concepteur (6.0 s, fr, LTR)",
};