import React from "react";
import { useCurrentFrame, interpolate } from "remotion";
import { COLORS, DUR, EASING, FONTS, SPACING } from "../theme";

/**
 * Mascot — mascotte discrète en bas à droite de l'écran de fin (plan 6).
 * Pastille ronde Navy 100 avec icône blanche simplifiée (ici un "✓" stylisé)
 * représentant la validation/validation du apprentissage.
 */
export const Mascot: React.FC<{ delay?: number }> = ({ delay = 0 }) => {
  const frame = useCurrentFrame();
  const inT = interpolate(frame - delay, [0, DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        top: SPACING.xl,
        right: SPACING.xxl,
        display: "inline-flex",
        alignItems: "center",
        justifyContent: "center",
        width: 48,
        height: 48,
        background: COLORS.brand.primary,
        borderRadius: "50%",
        color: COLORS.text.primary,
        fontFamily: FONTS.body,
        fontWeight: 700,
        fontSize: 24,
        opacity: interpolate(inT, [0, 0.5], [0, 1]),
        transform: `translateY(${interpolate(inT, [0, 1], [14, 0])}px)`,
      }}
    >
      ✓
    </div>
  );
};