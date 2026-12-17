import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, DUR, EASING, STAGGER, PANEL, SHADOWS, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S06 — MFA in action: password plus one-time code
 * Lesson: identify-and-access-management (en, LTR), chapter C2 — 44.5 s / 1335 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "Two independent factors block stolen passwords" (LTR, centré).
 *  - Flux de connexion : formulaire (login-form) → téléphone (phone) → formulaire → coche verte / croix rouge.
 *  - SmartArrow dessine le flux avec direction "right" (LTR), écart STAGGER = 6 images.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 44,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S06Process: React.FC = () => {
  const accent = COLORS.brand.primary;
  const frame = useCurrentFrame();

  const titleDelay = 12;
  const arrow1Delay = 60;
  const arrow2Delay = arrow1Delay + STAGGER * 2; // 72
  const arrow3Delay = arrow2Delay + STAGGER * 2; // 84
  const resultDelay = arrow3Delay + STAGGER * 2; // 96

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell
        chapter="Authentication factors and multi-factor authentication (MFA)"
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
                title="Two independent factors block stolen passwords"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* Étape 1 : formulaire de connexion (gauche) */}
            <div
              style={{
                position: "absolute",
                left: 80,
                top: "42%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 16,
                opacity: interpolate(frame - titleDelay - STAGGER, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <Icon name="login-form" size={96} color={accent} delay={titleDelay + STAGGER} />
              <div
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.caption,
                  color: COLORS.text.secondary,
                  textAlign: "center",
                }}
              >
                Username + Password
              </div>
            </div>

            {/* Flèche 1 : formulaire → téléphone */}
            <SmartArrow
              direction="right"
              length={260}
              color={accent}
              delay={arrow1Delay}
            />

            {/* Étape 2 : téléphone avec code OTP (droite) */}
            <div
              style={{
                position: "absolute",
                right: 80,
                top: "42%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 14,
                opacity: interpolate(frame - arrow1Delay - STAGGER, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <Icon name="phone" size={96} color={accent} delay={arrow1Delay + STAGGER} />
              <div
                style={{
                  width: 170,
                  height: 300,
                  borderRadius: 24,
                  background: PANEL.background,
                  border: PANEL.border,
                  display: "flex",
                  flexDirection: "column",
                  alignItems: "center",
                  padding: 16,
                  gap: 10,
                  boxShadow: SHADOWS.softCard,
                }}
              >
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption,
                    color: COLORS.text.secondary,
                    letterSpacing: 2,
                    textAlign: "center",
                  }}
                >
                  ONE-TIME CODE
                </div>
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: 40,
                    fontWeight: 700,
                    color: COLORS.text.primary,
                    letterSpacing: 6,
                    textAlign: "center",
                  }}
                >
                  123 456
                </div>
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption - 2,
                    color: accent,
                    fontWeight: 600,
                    textAlign: "center",
                  }}
                >
                  Expires in 30 s
                </div>
              </div>
            </div>

            {/* Flèche 2 : téléphone → résultat */}
            <SmartArrow
              direction="right"
              length={260}
              color={accent}
              delay={arrow2Delay}
            />

            {/* Résultat : coche verte / croix rouge */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: "62%",
                transform: "translateX(-50%)",
                display: "flex",
                gap: 32,
                opacity: interpolate(frame - resultDelay, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
                <Icon name="check-circle" size={48} color={COLORS.brand.primary} delay={resultDelay + STAGGER} />
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption,
                    color: COLORS.text.primary,
                    textAlign: "center",
                  }}
                >
                  Access granted
                </div>
              </div>
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
                <Icon name="alert-triangle" size={48} color={COLORS.brand.primary} delay={resultDelay + STAGGER * 2} />
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption,
                    color: COLORS.text.secondary,
                    textAlign: "center",
                  }}
                >
                  Access denied
                </div>
              </div>
            </div>
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S06_PROCESS_META = {
  id: "identify-and-access-management-s06-process",
  durationInFrames: 1335,
  component: S06Process as unknown as React.FC<Record<string, unknown>>,
  description: "MFA in action: password plus one-time code — process (44.5 s)",
};
