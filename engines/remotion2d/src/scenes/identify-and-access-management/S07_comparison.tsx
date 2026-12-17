import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { ComparisonSplit } from "../../components/ComparisonSplit";
import { COLORS, DUR, EASING, STAGGER, PANEL, SHADOWS, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S07 — RBAC and least privilege: minimum keys
 * Lesson: identify-and-access-management (en, LTR), chapter C3 — 44.5 s / 1335 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "Least privilege: only the access needed for the task" (LTR, centré).
 *  - Trousseau de clés par rôle (admin, enseignant, étudiant) ; un curseur retire les clés superflues jusqu'au minimum.
 *  - ComparisonSplit : deux panneaux (RBAC / privilège minimum) avec cases à cocher.
 *  - Icône keyring qui apparaît avec écart STAGGER = 6 images.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 44,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S07Comparison: React.FC = () => {
  const accent = COLORS.brand.primary;
  const frame = useCurrentFrame();

  const titleDelay = 12;
  const keyringDelay = titleDelay + STAGGER; // 18

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell
        chapter="Authorization models: RBAC and least privilege"
        dir="ltr"
        showProgress
      >
        {/* Zoom lent sur la majeure partie de la scène */}
        <MicroCamera delay={40} duration={DUR.long * 6}>
          <div
            style={{
              position: "relative",
              width: "100%",
              height: "100%",
            }}
          >
            {/* Texte à l'écran — LTR, centré */}
            <div style={{ position: "absolute", left: 0, right: 0, top: 100, textAlign: "center" }}>
              <AnimatedTitle
                title="Least privilege: only the access needed for the task"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* Trousseau de clés (centre-gauche) */}
            <div
              style={{
                position: "absolute",
                left: 100,
                top: "40%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 16,
                opacity: interpolate(frame - keyringDelay, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <Icon name="keyring" size={96} color={accent} delay={keyringDelay} />
              <div
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.caption,
                  color: COLORS.text.primary,
                  textAlign: "center",
                }}
              >
                Role-based keyring
              </div>
            </div>

            {/* Panneaux de comparaison (centre-droite) */}
            <ComparisonSplit
              a={{
                title: "RBAC — permissions by role",
                points: ["Student: read", "Teacher: edit", "Admin: manage"],
                domain: "computer_science",
              }}
              b={{
                title: "Least privilege — minimum required",
                points: ["Minimum access only", "Review at role change", "No standing privileges"],
                domain: "computer_science",
              }}
              vsLabel="vs"
              delay={keyringDelay + STAGGER * 2}
              dir="ltr"
            />
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S07_COMPARISON_META = {
  id: "identify-and-access-management-s07-comparison",
  durationInFrames: 1335,
  component: S07Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "RBAC and least privilege: minimum keys — comparison (44.5 s)",
};
