import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { FlowArrow } from "../../components/FlowArrow";
import { DiagramLabel } from "../../components/DiagramLabel";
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
 * S11 — Mécanisme — étape 2 (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : deuxième étape — nœud numéroté Orange 100 relié par
 * flèche courbe, repère Orange 100 sur l'étape clé, texte DM Sans crème, fond
 * Navy 100.
 */
const BEATS = {
  nodeAt: 4,
  nodeFade: DUR.micro, // 8 images
  arrowAt: 12,
  labelAt: 20, // stagger 6 images après la flèche
  exitFade: DUR.micro, // 8 images
} as const;

export const S11Diagram: React.FC = () => {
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
            title="Étape 2 — repère Orange 100"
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
                2
              </span>
            </div>
            <FlowArrow x1={150} y1={122} x2={320} y2={122} delay={BEATS.arrowAt} />
            <DiagramLabel
              x={300 / 420 * 100}
              y={150 / 240 * 100}
              text="Étape clé — repère validé"
              term="Orange 100"
              side="right"
              linkLength={130}
              domain="biology"
              delay={BEATS.labelAt}
            />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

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

export const S11_DIAGRAM_META = {
  id: "test-design-v39-s11-diagram",
  durationInFrames: 180,
  component: S11Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Mécanisme — étape 2 (6,0 s, fr, LTR)",
};
