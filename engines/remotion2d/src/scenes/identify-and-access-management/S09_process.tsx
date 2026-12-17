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
 * S09 — Identity provider and SSO: one login, many services
 * Lesson: identify-and-access-management (en, LTR), chapter C4 — 44.5 s / 1335 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "SSO: log in once at the IdP, access many services" (LTR, centré).
 *  - Flux : Utilisateur → IdP → Jeton → Services (portail, bibliothèque, notes, messagerie).
 *  - SmartArrow dessine le flux avec direction "right" (LTR), écart STAGGER = 6 images.
 *  - Jeton qui passe d'une application à l'autre.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 44,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S09Process: React.FC = () => {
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
        chapter="Identity provider and single sign-on (SSO)"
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
                title="SSO: log in once at the IdP, access many services"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* Utilisateur (gauche) */}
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
              <Icon name="portal" size={96} color={accent} delay={titleDelay + STAGGER} />
              <div
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.caption,
                  color: COLORS.text.secondary,
                  textAlign: "center",
                }}
              >
                User
              </div>
            </div>

            {/* Flèche 1 : Utilisateur → IdP */}
            <SmartArrow
              direction="right"
              length={240}
              color={accent}
              delay={arrow1Delay}
            />

            {/* IdP (centre) */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                transform: "translateX(-50%)",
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
              <Icon name="token" size={96} color={accent} delay={arrow1Delay + STAGGER} />
              <div
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.caption,
                  color: COLORS.text.primary,
                  textAlign: "center",
                }}
              >
                Identity Provider
              </div>
            </div>

            {/* Flèche 2 : IdP → Jeton */}
            <SmartArrow
              direction="right"
              length={240}
              color={accent}
              delay={arrow2Delay}
            />

            {/* Services (droite) */}
            <div
              style={{
                position: "absolute",
                right: 80,
                top: "42%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 14,
                opacity: interpolate(frame - arrow2Delay - STAGGER, [0, DUR.medium], [0, 1], {
                  easing: EASING,
                  extrapolateLeft: "clamp",
                  extrapolateRight: "clamp",
                }),
              }}
            >
              <Icon name="portal" size={96} color={accent} delay={arrow2Delay + STAGGER} />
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
                  SERVICES
                </div>
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.caption,
                    color: COLORS.text.primary,
                    textAlign: "center",
                  }}
                >
                  Portal · Library · Gradebook · Mail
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

export const S09_PROCESS_META = {
  id: "identify-and-access-management-s09-process",
  durationInFrames: 1335,
  component: S09Process as unknown as React.FC<Record<string, unknown>>,
  description: "Identity provider and SSO: one login, many services — process (44.5 s)",
};
