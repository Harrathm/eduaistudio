import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING } from "../theme";

/**
 * FlowArrow — flèche courbe tracée (motif design v2 « flowArrow »).
 * Tracé ease-out-expo, aplat Orange 100, tête de flèche à l'arrivée.
 * La flèche se dessine puis reste stable : aucun rebond, aucune pulsation,
 * aucun halo. Utilisée pour les mécanismes étape par étape (plan 4).
 */
export const FlowArrow: React.FC<{
  /** Origine X du tracé (px) */
  x1: number;
  /** Origine Y du tracé (px) */
  y1: number;
  /** Extrémité X du tracé (px) */
  x2: number;
  /** Extrémité Y du tracé (px) */
  y2: number;
  /** Couleur du tracé — thème uniquement */
  color?: string;
  /** Épaisseur du trait (px) */
  thickness?: number;
  /** Délai avant le tracé (images) */
  delay?: number;
  /** Durée du tracé en images */
  duration?: number;
}> = ({
  x1,
  y1,
  x2,
  y2,
  color = COLORS.brand.primary,
  thickness = 5,
  delay = 0,
  duration = DUR.medium,
}) => {
  const frame = useCurrentFrame();

  // Point de contrôle pour la courbe (carré arrondi vers l'extérieur)
  const cx1 = x1 + (x2 - x1) * 0.35;
  const cy1 = y1;
  const cx2 = x2 - (x2 - x1) * 0.35;
  const cy2 = y2;

  const draw = interpolate(frame - delay, [0, duration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // La tête apparaît quand le tracé est presque terminé (pas de pulsation)
  const headOpacity = interpolate(draw, [0.78, 1], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const dx = x2 - x1;
  const dy = y2 - y1;
  const angle = (Math.atan2(dy, dx) * 180) / Math.PI;
  const head = 16;

  const ox = Math.min(x1, x2) - 30;
  const oy = Math.min(y1, y2) - 30;

  return (
    <svg
      width={Math.abs(x2 - x1) + 60}
      height={Math.abs(y2 - y1) + 60}
      style={{
        position: "absolute",
        left: ox,
        top: oy,
        pointerEvents: "none",
      }}
    >
      <path
        d={`M ${x1 - ox} ${y1 - oy} Q ${cx1 - ox} ${cy1 - oy} ${cx2 - ox} ${cy2 - oy} ${x2 - ox} ${y2 - oy}`}
        stroke={color}
        strokeWidth={thickness}
        strokeLinecap="round"
        strokeLinejoin="round"
        fill="none"
        pathLength={1}
        strokeDasharray="1"
        strokeDashoffset={1 - draw}
      />
      {/* Tête de flèche — pleine Orange 100, pose nette à l'arrivée */}
      <path
        d={`M 0 ${-head * 0.6} L ${head * 0.8} ${head * 0.6} L ${-head * 0.8} ${head * 0.6} Z`}
        stroke="none"
        fill={color}
        transform={`translate(${x2 - ox}px, ${y2 - oy}px) rotate(${angle})`}
        opacity={headOpacity}
      />
    </svg>
  );
};
