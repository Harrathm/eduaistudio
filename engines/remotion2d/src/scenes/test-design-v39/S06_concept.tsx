import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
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
 * S06 — Contexte — étiquettes à filet (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : étiquettes à filet fin blanc 30 % avec coude à 90°,
 * ancres Orange 100 Ø 6 px, texte DM Sans crème, schéma de contexte annoté
 * sur fond Navy 100. Une étiquette à la fois, stagger 6 images.
 */
const BEATS = {
  label1At: 4,
  label2At: 10,
  label3At: 16,
  exitFade: DUR.micro, // 8 images
} as const;

export const S06Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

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
          }}
        >
          <AnimatedTitle
            title="Leader line — étiquette à filet fin"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={DUR.micro}
            rise={0}
            underline
            delay={0}
          />

          {/* Schéma de contexte : trois points annotés par des étiquettes à filet */}
          <div style={{ position: "relative", width: 900, height: 420 }}>
            {[0, 1, 2].map((i) => {
              const cx = 200 + i * 340;
              const cy = 210;
              return (
                <React.Fragment key={i}>
                  <DiagramLabel
                    x={cx / 900 * 100}
                    y={cy / 420 * 100}
                    text={`Terme ${i + 1}`}
                    term="Design charte"
                    side={i % 2 === 0 ? "right" : "left"}
                    linkLength={140}
                    domain="biology"
                    delay={BEATS.label1At + i * 6}
                  />
                </React.Fragment>
              );
            })}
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

export const S06_CONCEPT_META = {
  id: "test-design-v39-s06-concept",
  durationInFrames: 180,
  component: S06Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Contexte — étiquettes à filet (6,0 s, fr, LTR)",
};
