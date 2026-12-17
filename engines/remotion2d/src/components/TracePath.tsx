import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, EASING } from "../theme";

/**
 * TracePath — un trait SVG qui se dessine progressivement (déplacement d'un
 * trajet, d'un processus, d'une frontière) au rythme de la voix off.
 * Primitive motion v3.9 : aucun halo, aucune lueur — un aplats de couleur
 * tracé une seule fois, ease-out-expo (anti-slop v3.8).
 */
export const TracePath: React.FC<{
  /** données du chemin SVG (attribut d) */
  d: string;
  width?: number;
  height?: number;
  /** viewBox explicite (défaut: 0 0 width height) */
  viewBox?: string;
  color?: string;
  strokeWidth?: number;
  /** délai en images avant le début du tracé */
  delay?: number;
  /** durée du tracé (images) */
  drawDuration?: number;
  style?: React.CSSProperties;
}> = ({
  d,
  width = 960,
  height = 540,
  viewBox,
  color = COLORS.brand.primary,
  strokeWidth = 6,
  delay = 0,
  drawDuration = 45,
  style,
}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [delay, delay + drawDuration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <svg
      width={width}
      height={height}
      viewBox={viewBox ?? `0 0 ${width} ${height}`}
      style={{ overflow: "visible", ...style }}
    >
      <path
        d={d}
        fill="none"
        stroke={color}
        strokeWidth={strokeWidth}
        strokeLinecap="round"
        pathLength={100}
        strokeDasharray={100}
        strokeDashoffset={100 * (1 - p)}
      />
    </svg>
  );
};
