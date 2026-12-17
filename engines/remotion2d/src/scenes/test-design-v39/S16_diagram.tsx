import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { FlowArrow } from "../../components/FlowArrow";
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
 * S16 — Mécanisme — fin de séquence (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : dernier nœud Orange 100 posé, flèche courbe concluant le
 * mécanisme, aucun dégradé ni ombre portée, aplats navy et orange pleins,
 * stabilité sur l'image finale.
 */
const BEATS = {
  nodeAt: 4,
  nodeFade: DUR.micro,
  arrowAt: 12,
  exitFade: DUR.micro,
} as const;

export const S16Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const nodeIn = interpolate(frame, [BEATS.nodeAt, BEATS.nodeAt + BEATS.nodeFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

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
            title="Fin du mécanisme — stabilité"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.nodeFade}
            rise={0}
            underline
            delay={BEATS.nodeAt}
          />

          <div
            style={{
              position: "relative",
              width: 420,
              height: 240,
              opacity: nodeIn,
              transform: `translateY(${interpolate(nodeIn, [0, 1], [14, 0])}px)`,
            }}
          >
            <div
              style={{
                position: "absolute",
                left: 60,
                top: 90,
                width: 64,
                height: 64,
                borderRadius: "50%",
                background: COLORS.brand.primary,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              <span
                style={{
                  fontFamily: FONTS.heading,
                  fontWeight: 800,
                  fontSize: 30,
                  color: COLORS.text.onBrand,
                }}
              >
                5
              </span>
            </div>
            <FlowArrow x1={150} y1={122} x2={320} y2={122} delay={BEATS.arrowAt} />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = slide */}
      <TransitionStack kind="slide" direction="in" duration={DUR.micro} />

      {/* transitions.out = fade */}
      {frame >= durationInFrames - BEATS.exitFade ? (
        <div
          style={{
            position: "absolute",
            inset: 0,
            background: COLORS.bg.deep,
            opacity: interpolate(
              frame,
              [durationInFrames - BEATS.exitFade, durationInFrames],
              [0, 1],
              { easing: EASING, extrapolateLeft: "clamp", extrapolateRight: "clamp" },
            ),
            pointerEvents: "none",
          }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

export const S16_DIAGRAM_META = {
  id: "test-design-v39-s16-diagram",
  durationInFrames: 180,
  component: S16Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Mécanisme — fin de séquence (6,0 s, fr, LTR)",
};
