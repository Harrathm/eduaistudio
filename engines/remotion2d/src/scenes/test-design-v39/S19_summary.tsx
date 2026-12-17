import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { TransitionStack } from "../../components/TransitionStack";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../../theme";

/**
 * S19 — Synthèse — polices charte (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : récapitulatif typographique — titres Cormorant Garamond,
 * corps DM Sans, repli arabe Cairo et Tajawal, tous sur fond Navy 100 sans
 * dégradé.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro,
  line1At: 14,
  line2At: 20,
  line3At: 26,
  exitFade: DUR.micro,
} as const;

export const S19Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const line = (text: string, delay: number, accent: boolean) => {
    const inT = interpolate(frame - delay, [0, DUR.micro], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
    return (
      <div
        key={text}
        style={{
          opacity: inT,
          transform: `translateY(${interpolate(inT, [0, 1], [14, 0])}px)`,
          fontFamily: accent ? FONTS.heading : FONTS.body,
          fontWeight: accent ? 800 : 500,
          fontSize: accent ? TEXT_SIZES.label : TEXT_SIZES.caption,
          color: accent ? COLORS.text.primary : COLORS.text.secondary,
          lineHeight: 1.4,
          textAlign: "center",
          maxWidth: 860,
        }}
      >
        {text}
      </div>
    );
  };

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Nouveau design typographique"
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
          <AnimatedTitle
            title="Cormorant Garamond titres · DM Sans corps"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline
            delay={BEATS.titleAt}
          />

          {line("Titres : Cormorant Garamond — repli arabe Cairo", BEATS.line1At, true)}
          {line("Corps et interface : DM Sans — repli arabe Tajawal", BEATS.line2At, false)}
          {line("Interligne 1,45 · ≤ 12 mots par élément · Navy 100 pur", BEATS.line3At, false)}
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      {/* transitions.out = slide */}
      {frame >= durationInFrames - BEATS.exitFade ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: COLORS.bg.deep,
            transform: `translateX(${interpolate(
              frame,
              [durationInFrames - BEATS.exitFade, durationInFrames],
              [0, 100],
              { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
            )}%)`,
            transformOrigin: "right",
            pointerEvents: "none",
          }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

export const S19_SUMMARY_META = {
  id: "test-design-v39-s19-summary",
  durationInFrames: 180,
  component: S19Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse — polices charte (6,0 s, fr, LTR)",
};
