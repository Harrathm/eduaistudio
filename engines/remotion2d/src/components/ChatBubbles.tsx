import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import type { CSSProperties } from "react";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, domainColor } from "../theme";

/**
 * ChatBubbles — bulles de dialogue (motif design v2 « chatBubbles »).
 * Bulle plate avec queue, texte blanc sur Navy 85, utilisée pour la réponse
 * du tuteur IA dans les accroches. Apparition ease-out-expo avec delay.
 */
export const ChatBubbles: React.FC<{
  /** Texte de la bulle (≤ 12 mots recommandé) */
  text: string;
  /** Délai d'apparition (images) */
  delay?: number;
  /** Couleur du texte / bordure — thème uniquement */
  domain?: string;
  /** Largeur max de la bulle (px) */
  maxWidth?: number;
  /** Style CSS supplémentaire (positionnement) */
  style?: CSSProperties;
}> = ({ text, delay = 0, domain, maxWidth = 320, style }) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);
  const isActive = interpolate(frame - delay, [0, DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        opacity: interpolate(isActive, [0, 0.5], [0, 1]),
        transform: `translateX(${interpolate(isActive, [0, 1], [24, 0])}px)`,
        ...style,
      }}
    >
      <div
        style={{
          display: "inline-block",
          maxWidth,
          padding: `${SPACING.s}px ${SPACING.m}px`,
          background: COLORS.bg.surface,
          border: `1.5px solid ${COLORS.panel.border}`,
          borderRadius: RADIUS.l,
          borderBottomRightRadius: 0,
          color: COLORS.text.primary,
          fontFamily: FONTS.body,
          fontSize: TEXT_SIZES.label,
          lineHeight: 1.35,
          position: "relative",
        }}
      >
        {text}
        {/* Queue de la bulle (en bas à droite) */}
        <div
          style={{
            position: "absolute",
            bottom: -10,
            right: 20,
            width: 0,
            height: 0,
            borderLeft: "10px solid transparent",
            borderRight: "10px solid transparent",
            borderTop: `10px solid ${COLORS.bg.surface}`,
          }}
        />
      </div>
    </div>
  );
};
