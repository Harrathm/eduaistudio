import React from "react";
import { useCurrentFrame, interpolate } from "remotion";
import { COLORS, DUR, EASING, FONTS, SPACING } from "../theme";

/**
 * FooterBand — bandeau calligraphié en bas de l'écran de fin (plan 6).
 * Affiche "علوم الحياة والأرض" (Sciences de la vie et de la terre) en arabe calligraphié
 * avec le URL eduai.learning en dessous. Fonds transparent, texte Navy 100.
 */
export const FooterBand: React.FC<{ delay?: number }> = ({ delay = 0 }) => {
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
        bottom: 0,
        left: 0,
        right: 0,
        padding: `${SPACING.xl}px ${SPACING.xxl}px`,
        textAlign: "center",
        color: COLORS.text.primary,
        fontFamily: FONTS.heading,
        fontSize: 24,
        fontWeight: 700,
        lineHeight: 1.4,
        opacity: interpolate(inT, [0, 0.5], [0, 1]),
        transform: `translateY(${interpolate(inT, [0, 1], [14, 0])}px)`,
      }}
    >
      <div dir="rtl">علوم الحياة والأرض</div>
      <div>{"eduai.learning"}</div>
    </div>
  );
};