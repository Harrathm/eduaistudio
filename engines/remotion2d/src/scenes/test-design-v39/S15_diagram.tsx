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
  RADIUS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../../theme";

/**
 * S15 — Mécanisme — respect anti-slop (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : récapitulatif visuel — zéro dégradé, zéro halo, zéro
 * ombre portée, zéro vitre dépoli ; la profondeur vient des aplats Navy 100
 * → 85 → 65 et des filets.
 */
const BEATS = {
  titleAt: 4,
  titleFade: DUR.micro,
  linesAt: 14,
  exitFade: DUR.micro,
} as const;

export const S15Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const lines = [
    "Zéro dégradé décoratif — aplats charte uniquement",
    "Zéro halo et zéro ombre portée",
    "Zéro vitre dépoli (glassmorphism) interdit",
    "Profondeur : Navy 100 → 85 → 65 et filets",
  ];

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
            title="Anti-slop v3.8 — zéro dégradé, zéro halo"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline
            delay={BEATS.titleAt}
          />

          {/* Échantillons de surfaces Navy 100 / 85 / 65 pour montrer la hiérarchie */}
          <div
            style={{
              display: "flex",
              gap: SPACING.m,
              opacity: frame >= BEATS.linesAt ? 1 : 0,
            }}
          >
            {["Navy 100", "Navy 85", "Navy 65"].map((label, i) => {
              const bg = i === 0 ? COLORS.bg.deep : i === 1 ? COLORS.bg.surface : COLORS.bg.raised;
              return (
                <div
                  key={label}
                  style={{
                    width: 150,
                    height: 90,
                    background: bg,
                    border: `1.5px solid ${COLORS.panel.border}`,
                    borderRadius: RADIUS.m,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption,
                    color: COLORS.text.primary,
                  }}
                >
                  {label}
                </div>
              );
            })}
          </div>

          {lines.map((line, i) => (
            <div
              key={line}
              style={{
                opacity: frame >= BEATS.linesAt + i * 6 ? 1 : 0,
                fontFamily: FONTS.body,
                fontSize: TEXT_SIZES.caption,
                color: COLORS.text.secondary,
                marginTop: 10,
              }}
            >
              {line}
            </div>
          ))}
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

export const S15_DIAGRAM_META = {
  id: "test-design-v39-s15-diagram",
  durationInFrames: 180,
  component: S15Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Mécanisme — respect anti-slop (6,0 s, fr, LTR)",
};
