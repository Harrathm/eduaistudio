import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { EndCard } from "../../components/EndCard";
import { COLORS, DUR, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S11 — Outro: keep your access safe
 * Lesson: identify-and-access-management (en, LTR) — 12.0 s / 360 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "Subscribe — next lesson: IAM risks and mitigations" (LTR, centré).
 *  - EndCard : logo EDUAI Learning (blanc, statique), CTA d'abonnement, prochaine leçon.
 *  - Icône graduation-cap.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 12 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S11Outro: React.FC = () => {
  const accent = COLORS.brand.primary;
  const frame = useCurrentFrame();

  const titleDelay = 12;

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell chapter={null} dir="ltr" showProgress>
        {/* Zoom lent sur la majeure partie de la scène */}
        <MicroCamera delay={40} duration={DUR.long * 2}>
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
                title="Subscribe — next lesson: IAM risks and mitigations"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* Icône graduation-cap */}
            <div
              style={{
                opacity: interpolate(frame - titleDelay - 30, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <Icon name="graduation-cap" size={72} color={accent} delay={titleDelay} />
            </div>

            {/* EndCard — logo, CTA, prochaine leçon */}
            <EndCard
              lessonTitle="Identity and Access Management (IAM)"
              cta="Subscribe to EDUAI Learning"
              nextLesson="IAM risks and mitigations"
              dir="ltr"
              nextLessonLabel="Next lesson:"
              footer="Know who is in, and limit what they can do."
            />
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S11_OUTRO_META = {
  id: "identify-and-access-management-s11-outro",
  durationInFrames: 360,
  component: S11Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Outro: keep your access safe — outro (12.0 s)",
};
