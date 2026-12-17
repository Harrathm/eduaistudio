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
 * S10 — Mécanisme — flèche de flux étape 1 (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : première étape du mécanisme — nœud numéroté Orange 100,
 * flèche courbe Orange 100 tracée à la voix (400 ms), fond Navy 100 conservé,
 * aplats pleins uniquement.
 */
const BEATS = {
  nodeAt: 4,
  nodeFade: DUR.micro, // 8 images
  arrowAt: 12, // tracé de la flèche 400 ms ≈ 12 images
  exitFade: DUR.micro, // 8 images
} as const;

export const S10Diagram: React.FC = () => {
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
            title="Étape 1 — flèche courbe Orange 100"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.nodeFade}
            rise={0}
            underline
            delay={BEATS.nodeAt}
          />

          {/* Nœud numéroté Orange 100 */}
          <div
            style={{
              position: "relative",
              width: 320,
              height: 220,
              opacity: nodeIn,
              transform: `translateY(${interpolate(nodeIn, [0, 1], [14, 0])}px)`,
            }}
          >
            <div
              style={{
                position: "absolute",
                left: 60,
                top: 60,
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
                1
              </span>
            </div>
            {/* Flèche courbe Orange 100 tracée ease-out-expo */}
            <FlowArrow x1={160} y1={110} x2={270} y2={110} delay={BEATS.arrowAt} />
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

export const S10_DIAGRAM_META = {
  id: "test-design-v39-s10-diagram",
  durationInFrames: 180,
  component: S10Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Mécanisme — flèche de flux étape 1 (6,0 s, fr, LTR)",
};
