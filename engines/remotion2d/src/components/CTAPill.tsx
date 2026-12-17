import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, TEXT_SIZES } from "../theme";

/**
 * CTAPill — pastille pleine Orange 100 à texte Navy 100 (motif design v2
 * « ctaPill »). Bouton d'appel à l'action de l'écran de fin (plan 6).
 * Aplat pur, aucun dégradé, aucune ombre, aucune bordure.
 */
export const CTAPill: React.FC<{
  /** Texte de l'appel à l'action (Navy 100) */
  text: string;
  /** Délai avant apparition (images) */
  delay?: number;
}> = ({ text, delay = 0 }) => {
  const frame = useCurrentFrame();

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
        padding: `${SPACING.m}px ${SPACING.xl}px`,
        background: COLORS.brand.primary,
        borderRadius: RADIUS.pill,
        opacity: interpolate(inT, [0, 0.5], [0, 1]),
        transform: `translateY(${interpolate(inT, [0, 1], [14, 0])}px)`,
      }}
    >
      <span
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 700,
          fontSize: TEXT_SIZES.label - 2,
          color: COLORS.text.onBrand,
        }}
      >
        {text}
      </span>
    </div>
  );
};
