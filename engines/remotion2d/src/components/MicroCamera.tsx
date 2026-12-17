import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import type { CSSProperties } from "react";
import { COLORS, DUR, EASING, MOTION, RADIUS, alpha } from "../theme";

/**
 * MicroCamera — wrapper zoom lent (motif design v2 « microCamera »).
 * Applique un Ken Burns doux (ease-out-expo, zoom plafonné à 110 %) sur ses
 * enfants, pour scruter un détail d'un visuel sans recourir à la 3D.
 * Aucune couleur ni durée en dur : tout provient de theme.ts.
 */
export const MicroCamera: React.FC<{
  /** Enfants à zoomer */
  children: React.ReactNode;
  /** Facteur de départ (défaut 1) */
  zoomFrom?: number;
  /** Facteur d'arrivée (défaut 1.1 = plafond zoomMax) */
  zoomTo?: number;
  /** Image de début du zoom */
  delay?: number;
  /** Durée du zoom en images */
  duration?: number;
  /** Style CSS supplémentaire (positionnement du cadre) */
  style?: CSSProperties;
}> = ({
  children,
  zoomFrom = 1,
  zoomTo = MOTION.zoomMax,
  delay = 0,
  duration = DUR.long,
  style,
}) => {
  const frame = useCurrentFrame();
  // Clamp de sécurité sur zoomTo (charte : ≤ 110 %)
  const safeZoomTo = Math.min(Math.max(zoomTo, 1), MOTION.zoomMax);
  const safeZoomFrom = Math.min(Math.max(zoomFrom, 1), safeZoomTo);

  const scale = interpolate(frame - delay, [0, duration], [safeZoomFrom, safeZoomTo], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        overflow: "hidden",
        borderRadius: RADIUS.s,
        ...style,
      }}
    >
      <div
        style={{
          transform: `scale(${scale})`,
          transformOrigin: "center",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {children}
      </div>
    </div>
  );
};
