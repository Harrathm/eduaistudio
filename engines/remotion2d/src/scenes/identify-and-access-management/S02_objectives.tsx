import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ChipRow } from "../../components/ChipRow";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  PANEL,
  RADIUS,
  SPACING,
  STAGGER,
  TEXT_SIZES,
} from "../../theme";

/**
 * S02 — Objectives: what you will master in this lesson (en, LTR, 20.5 s / 615 frames).
 *
 * Checklist card on a surface panel: title + six objective lines revealed one by
 * one with a 6-frame stagger; each line carries an orange checkmark that pops
 * with the theme ease-out-expo. Four chapter chips C1–C4 slide in below.
 * Fade in / fade out via TransitionStack. SceneShell provides the navy
 * background and the progress bar (dir="ltr").
 *
 * Note on components: KineticText was not used — it hardcodes RTL direction and
 * is word-level karaoke, so it cannot render LTR checklist lines with checkmarks.
 * ChapterCard was not used — it is a full-screen chapter-break card, not a chip;
 * ChipRow is the correct component for C1–C4 slide-in chips.
 */

const TITLE_DELAY = 30;
const LINE_START = 70;
const CHIP_DELAY = 125;

const OBJECTIVES = [
  "Define identity and access management (IAM)",
  "Separate authentication from authorization",
  "Compare multi-factor authentication (MFA)",
  "Apply role-based access control (RBAC)",
  "Enforce the principle of least privilege",
  "Enable single sign-on (SSO)",
];

const CHAPTERS = [
  "C1 · Foundations: identity, authentication, authorization",
  "C2 · Authentication factors and multi-factor authentication (MFA)",
  "C3 · Authorization models: RBAC and least privilege",
  "C4 · Identity provider and single sign-on (SSO)",
];

/* Apparition ease-out-expo (thème) sur DUR.micro, calée sur la grille 6 images. */
const reveal = (frame: number, start: number) =>
  interpolate(frame, [start, start + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S02Objectives: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  /* Voile de sortie qui fond le contenu pendant le fondu enchaîné de fin. */
  const fadeOut = interpolate(
    frame,
    [durationInFrames - DUR.long, durationInFrames],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  return (
    <SceneShell dir="ltr">
      <TransitionStack kind="fade" direction="in" />
      <AbsoluteFill
        style={{
          alignItems: "center",
          justifyContent: "center",
          gap: SPACING.l,
          opacity: 1 - fadeOut,
        }}
      >
        <div
          style={{
            ...PANEL,
            borderRadius: RADIUS.l,
            padding: SPACING.xl,
            display: "flex",
            flexDirection: "column",
            gap: SPACING.l,
            width: "100%",
            maxWidth: 1040,
            direction: "ltr",
          }}
        >
          <AnimatedTitle
            title="By the end: IAM, authn vs authz, MFA, RBAC, least privilege, SSO"
            align="left"
            delay={TITLE_DELAY}
            underline
          />

          <div
            style={{
              display: "flex",
              flexDirection: "column",
              gap: SPACING.s,
              width: "100%",
            }}
          >
            {OBJECTIVES.map((text, i) => {
              const t = reveal(frame, LINE_START + i * STAGGER);
              return (
                <div
                  key={i}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: SPACING.s,
                    opacity: t,
                    transform: `translateX(${(1 - t) * -28}px)`,
                  }}
                >
                  <div
                    style={{
                      width: 30,
                      height: 30,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      flexShrink: 0,
                      transform: `scale(${t})`,
                    }}
                  >
                    <Icon name="check-circle" size={26} color={COLORS.brand.primary} static />
                  </div>
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 500,
                      fontSize: TEXT_SIZES.label,
                      lineHeight: 1.4,
                      color: COLORS.text.primary,
                    }}
                  >
                    {text}
                  </div>
                </div>
              );
            })}
          </div>

          <ChipRow chips={CHAPTERS} delay={CHIP_DELAY} dir="ltr" align="left" gap={SPACING.m} />
        </div>
      </AbsoluteFill>
      <TransitionStack kind="fade" direction="out" />
    </SceneShell>
  );
};

export const S02_OBJECTIVES_META = {
  id: "identify-and-access-management-s02-objectives",
  durationInFrames: 615,
  component: S02Objectives as unknown as React.FC<Record<string, unknown>>,
  description:
    "Objectives: what you will master in this lesson — checklist card, six checkmarked lines, four chapter chips (20.5 s, en, LTR)",
};
