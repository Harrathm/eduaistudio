import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { DiagramLabel } from "../../components/DiagramLabel";
import { COLORS, DUR, EASING, FONTS, PANEL, SHADOWS, STAGGER, TEXT_SIZES } from "../../theme";

/**
 * S05 — Authentication factors: know, have, are
 * Lesson: identify-and-access-management (en, LTR), chapter C2 — 44.5 s / 1335 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "MFA: something you know + have + are" (6 mots, LTR, centré).
 *  - Trois badges empilés "Know / Have / Are" (DiagramLabel) qui s'allument
 *    en séquence, écart STAGGER = 6 images, apparition ease-out-expo.
 *  - Icônes phone et fingerprint, plus un écran de téléphone affichant un
 *    code à usage unique qui glisse depuis la droite.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 44,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S05Concept: React.FC = () => {
  const accent = COLORS.brand.primary;
  const frame = useCurrentFrame();

  const titleDelay = 12;
  const badgeDelay = (n: number) => titleDelay + STAGGER * (n + 1); // 18, 24, 30
  const phoneDelay = 38;

  // Écran téléphone avec code OTP — glissement depuis la droite (ease-out-expo)
  const phoneSlide = interpolate(frame - phoneDelay, [0, DUR.medium], [150, 0], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée — couvre l'écran puis s'efface (frames 0→DUR.micro) */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell
        chapter="Authentication factors and multi-factor authentication (MFA)"
        dir="ltr"
        showProgress
      >
        {/* Zoom lent sur la majeure partie de la scène : évite le gel visuel */}
        <MicroCamera delay={60} duration={DUR.long * 6}>
          <div
            style={{
              position: "relative",
              width: "100%",
              height: "100%",
            }}
          >
            {/* Texte à l'écran — 6 mots, LTR, centré (ease-out-expo) */}
            <div style={{ position: "absolute", left: 0, right: 0, top: 120, textAlign: "center" }}>
              <AnimatedTitle
                title="MFA: something you know + have + are"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* Badges empilés : Know / Have / Are (écart STAGGER = 6 images) */}
            <DiagramLabel
              x={26}
              y={42}
              text="Know"
              term="password"
              side="right"
              linkLength={220}
              dir="ltr"
              delay={badgeDelay(0)}
            />
            <DiagramLabel
              x={26}
              y={52}
              text="Have"
              term="phone, token"
              side="right"
              linkLength={220}
              dir="ltr"
              delay={badgeDelay(1)}
            />
            <DiagramLabel
              x={26}
              y={62}
              text="Are"
              term="fingerprint"
              side="right"
              linkLength={220}
              dir="ltr"
              delay={badgeDelay(2)}
            />

            {/* Côté téléphone : icône, écran OTP (glissé), empreinte */}
            <div
              style={{
                position: "absolute",
                right: 110,
                top: "44%",
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 14,
                transform: `translateX(${phoneSlide}px)`,
              }}
            >
              <Icon name="phone" size={56} color={accent} delay={phoneDelay} />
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
              <Icon name="fingerprint" size={40} color={accent} delay={phoneDelay + STAGGER} />
            </div>
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie — couvre l'écran et s'opacifie à la fin de la scène */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S05_CONCEPT_META = {
  id: "identify-and-access-management-s05-concept",
  durationInFrames: 1335,
  component: S05Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Authentication factors: know, have, are — concept (44.5 s)",
};
