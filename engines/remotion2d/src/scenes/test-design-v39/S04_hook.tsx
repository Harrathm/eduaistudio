import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { TransitionStack } from "../../components/TransitionStack";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  RADIUS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../../theme";

/**
 * S04 — Accroche — duo et puces de contenu (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : cluster latéral duo enseignante-élève, bulle du tuteur IA
 * en réponse, rangée de puces Navy 85 annonçant le contenu, stagger 6 images
 * par puce, fond Navy 100.
 */
const BEATS = {
  clusterAt: 2,
  clusterFade: DUR.micro, // 8 images
  chipsAt: 12, // premier décalage de puce
  exitFade: DUR.micro, // 8 images
} as const;

export const S04Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const clusterIn = interpolate(frame, [BEATS.clusterAt, BEATS.clusterAt + BEATS.clusterFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Présentation du studio"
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
          {/* Cluster latéral simplifié : deux aplats reliés par une bulle IA */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.m,
              opacity: clusterIn,
              transform: `translateX(${interpolate(clusterIn, [0, 1], [-30, 0])}px)`,
            }}
          >
            <div
              style={{
                width: 70,
                height: 70,
                borderRadius: "50%",
                background: COLORS.bg.surface,
                border: `1.5px solid ${COLORS.panel.border}`,
              }}
            />
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                gap: 4,
                padding: `${SPACING.s}px ${SPACING.m}px`,
                background: COLORS.bg.raised,
                border: `1.5px solid ${COLORS.panel.border}`,
                borderRadius: RADIUS.m,
              }}
            >
              <span style={{ fontFamily: FONTS.body, fontSize: 24, color: COLORS.text.secondary }}>
                Tuteur IA
              </span>
              <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted }}>
                en réponse
              </span>
            </div>
            <div
              style={{
                width: 70,
                height: 70,
                borderRadius: "50%",
                background: COLORS.bg.surface,
                border: `1.5px solid ${COLORS.panel.border}`,
              }}
            />
          </div>

          {/* Rangée de puces Navy 85, stagger 6 images par puce */}
          <ChipRow
            chips={["LMS", "IA générative", "SaaS", "Academy"]}
            domain="biology"
            delay={BEATS.chipsAt}
            align="center"
            size={TEXT_SIZES.chip}
            dir="ltr"
          />
        </div>
      </SceneShell>

      {/* transitions.in = slide */}
      <TransitionStack kind="slide" direction="in" duration={BEATS.clusterFade} />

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

export const S04_HOOK_META = {
  id: "test-design-v39-s04-hook",
  durationInFrames: 180,
  component: S04Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Accroche — duo et puces de contenu (6,0 s, fr, LTR)",
};
