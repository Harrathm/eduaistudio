import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, FONTS, TEXT_SIZES } from "../theme";

/**
 * TypewriterText — révélation progressive du texte caractère par caractère.
 * Déterministe (basé sur la frame), sans curseur clignotant (pas de boucle).
 * Utile pour définitions, termes clés, ou mise en avant d'une phrase.
 */
export const TypewriterText: React.FC<{
  text: string;
  /** délai en images avant de commencer */
  delay?: number;
  /** nombre d'images par caractère */
  framesPerChar?: number;
  /** taille du texte (px) */
  size?: number;
  /** couleur du texte */
  color?: string;
  /** police: heading ou body */
  font?: "heading" | "body";
  /** alignement */
  align?: "left" | "right" | "center";
  /** poids */
  weight?: number;
  /** direction (rtl pour arabe, ltr pour fr/en) */
  dir?: "rtl" | "ltr";
  /** style additionnel */
  style?: React.CSSProperties;
}> = ({
  text,
  delay = 0,
  framesPerChar = 2,
  size = TEXT_SIZES.label,
  color = COLORS.text.primary,
  font = "body",
  align = "right",
  weight = 500,
  dir = "rtl",
  style,
}) => {
  const frame = useCurrentFrame();
  const local = Math.max(0, frame - delay);
  const visibleCount = Math.min(text.length, Math.floor(local / framesPerChar));
  const shown = text.slice(0, visibleCount);
  const rest = text.slice(visibleCount);

  // léger fondu global à l'entrée (pose nette)
  const opacity = interpolate(local, [0, 6], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      dir={dir}
      style={{
        fontFamily: FONTS[font],
        fontSize: size,
        fontWeight: weight,
        color,
        textAlign: align,
        lineHeight: 1.5,
        opacity,
        whiteSpace: "pre-wrap",
        ...style,
      }}
    >
      <span>{shown}</span>
      <span style={{ opacity: 0 }}>{rest}</span>
    </div>
  );
};
