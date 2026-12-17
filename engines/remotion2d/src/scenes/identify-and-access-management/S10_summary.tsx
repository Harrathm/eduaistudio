import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SummaryMap } from "../../components/SummaryMap";
import { SmartArrow } from "../../components/SmartArrow";
import { TransitionStack } from "../../components/TransitionStack";
import { MicroCamera } from "../../components/MicroCamera";
import { COLORS, DUR, EASING, STAGGER, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S10 — Summary map: five IAM essentials
 * Lesson: identify-and-access-management (en, LTR) — 39.5 s / 1185 frames.
 *
 * Visuel :
 *  - Titre à l'écran : "IAM essentials: identify, authenticate, authorize, MFA, least privilege, SSO" (LTR, centré).
 *  - SummaryMap avec 6 nœuds : Identification → Authentification → Autorisation → MFA → Privilège minimum → SSO.
 *  - Lignes de connexion dessinées par SmartArrow avec écart STAGGER = 6 images.
 *  - MicroCamera : zoom lent (≤ 110 %) pour éviter le gel visuel sur 39,5 s.
 *  - Transitions : fondu entrant/sortant (TransitionStack).
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S10Summary: React.FC = () => {
  const accent = COLORS.brand.primary;
  const frame = useCurrentFrame();

  const titleDelay = 12;
  const mapDelay = 40;

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell chapter={null} dir="ltr" showProgress>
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
                title="IAM essentials: identify, authenticate, authorize, MFA, least privilege, SSO"
                align="center"
                delay={titleDelay}
                easing="expo"
                enterFrames={DUR.medium}
              />
            </div>

            {/* SummaryMap — 6 nœuds essentiels du IAM */}
            <SummaryMap
              center="IAM"
              branches={[
                { label: "Identification", term: "Identify" },
                { label: "Authentication", term: "Authenticate" },
                { label: "Authorization", term: "Authorize" },
                { label: "MFA", term: "Multi-factor" },
                { label: "RBAC / Least privilege", term: "Minimum access" },
                { label: "SSO", term: "Single sign-on" },
              ]}
              domain="computer_science"
              delay={mapDelay}
            />
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S10_SUMMARY_META = {
  id: "identify-and-access-management-s10-summary",
  durationInFrames: 1185,
  component: S10Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Summary map: five IAM essentials — summary (39.5 s)",
};
