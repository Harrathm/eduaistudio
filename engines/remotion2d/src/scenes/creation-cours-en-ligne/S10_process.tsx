import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S10 — Process : « Storyboard pédagogique avant production » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * quatre cases « 1 Titre / 2 Contenu / 3 Média / 4 Activité » reliées par
 * flèches SmartArrow vers la droite (LTR), icône écran/activité en appui.
 * Panneau opaque, aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond, stagger 6) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   cases et flèches apparaissent séquentiellement de gauche à droite ;
 *   sortie : fondu frames 172→180.
 */
const STEPS = ["Titre", "Contenu", "Média", "Activité"] as const;

const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  case0At: 10,
  caseStep: 14,
  arrowLag: 8,
  exitFade: DUR.micro, // 8 images
} as const;

const nodeOpacity = (frame: number, at: number) =>
  interpolate(frame, [at, at + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S10Process: React.FC = () => {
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
            title="Storyboard pédagogique : plan avant production"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Quatre cases écran par écran + flèches vers la droite (LTR) */}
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
            {STEPS.map((step, i) => {
              const at = BEATS.case0At + i * BEATS.caseStep;
              return (
                <React.Fragment key={step}>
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
                      {step}
                    </span>
                  </div>
                  {i < STEPS.length - 1 && (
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
            {/* Icône écran/activité (remplacement de « document » absente du kiosque) */}
            <Icon
              name="activity"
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

export const S10_PROCESS_META = {
  id: "creation-cours-en-ligne-s10-process",
  durationInFrames: 180,
  component: S10Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Storyboard pédagogique avant production (6.0 s, fr, LTR)",
};
