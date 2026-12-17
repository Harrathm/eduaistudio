import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  RADIUS,
  SPACING,
  TEXT_SIZES,
  domainColor,
} from "../theme";

/**
 * BadgePanel — panneau officiel (motif design v2 « badgePanel »).
 * Panneau Navy 85 opaque bordé Navy 65, filet Orange 30 sur le bord
 * d'accroche, fanion officiel (pastille Orange 100) et texte blanc.
 * Utilisé pour « Programme Officiel Tunisien » (plan 2 / accroche).
 * Aucune ombre, aucun halo, aucun dégradé — aplats charte 2026 uniquement.
 */
export const BadgePanel: React.FC<{
  /** Titre principal du badge (blanc) */
  title: string;
  /** Sous-titre optionnel (crème) */
  subtitle?: string;
  /** Domaine pour l'accent et le fanion */
  domain?: string;
  /** Délai d'apparition en images */
  delay?: number;
  /** Direction de lecture (LTR pour fr/en) */
  dir?: "rtl" | "ltr";
}> = ({ title, subtitle, domain, delay = 0, dir = "ltr" }) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain); // Orange 100 (biology par défaut via theme)
  const filet = COLORS.orange.o30; // Orange 30 — filet du badge
  const isLtr = dir === "ltr";

  const inT = interpolate(frame - delay, [0, DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: SPACING.s,
        padding: `${SPACING.s}px ${SPACING.l}px`,
        background: COLORS.bg.surface,
        border: `1.5px solid ${COLORS.panel.border}`,
        borderLeft: `4px solid ${filet}`,
        borderRadius: RADIUS.m,
        opacity: interpolate(inT, [0, 0.5], [0, 1]),
        transform: `translateX(${isLtr ? (1 - inT) * 36 : -(1 - inT) * 36}px)`,
      }}
    >
      {/* Fanion officiel — pastille Orange 100 */}
      <span
        style={{
          width: 14,
          height: 14,
          borderRadius: RADIUS.s,
          backgroundColor: accent,
          flexShrink: 0,
        }}
      />
      <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
        <span
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 700,
            fontSize: TEXT_SIZES.label,
            color: COLORS.text.primary,
            lineHeight: 1.2,
          }}
        >
          {title}
        </span>
        {subtitle ? (
          <span
            style={{
              fontFamily: FONTS.body,
              fontSize: TEXT_SIZES.caption - 4,
              color: COLORS.text.secondary,
              lineHeight: 1.25,
            }}
          >
            {subtitle}
          </span>
        ) : null}
      </div>
    </div>
  );
};
