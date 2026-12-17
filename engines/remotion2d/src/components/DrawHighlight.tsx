import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, alpha, domainColor } from "../theme";

/**
 * DrawHighlight — surlignage plat qui se dessine derrière le contenu (une fois).
 * Effet "marker" éditorial : un aplat de couleur se déploie puis reste posé.
 * Pas de lueur, pas de dégradé, pas de boucle — v3.8 anti-slop.
 */
export const DrawHighlight: React.FC<{
  children: React.ReactNode;
  /** délai en images */
  delay?: number;
  /** durée du tracé (images) */
  duration?: number;
  /** couleur du surlignage (défaut: primaire de la charte) */
  color?: string;
  /** ou couleur par domaine */
  domain?: string;
  /** opacité de l'aplat (0-1) — rester sobre */
  opacity?: number;
  /** padding autour du contenu (px) */
  paddingX?: number;
  paddingY?: number;
  /** rayon de coin */
  radius?: number;
  /** origine du balayage */
  origin?: "left" | "right" | "center";
  /** style du conteneur externe */
  style?: React.CSSProperties;
}> = ({
  children,
  delay = 0,
  duration = DUR.medium,
  color,
  domain,
  opacity = 0.22,
  paddingX = 14,
  paddingY = 6,
  radius = 6,
  origin = "right",
  style,
}) => {
  const frame = useCurrentFrame();
  const local = frame - delay;
  const p = interpolate(local, [0, duration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const base = color ?? (domain ? domainColor(domain) : COLORS.brand.primary);
  const fill = alpha(base, opacity);

  const originMap: Record<string, string> = {
    left: "left center",
    right: "right center",
    center: "center center",
  };

  return (
    <span
      style={{
        position: "relative",
        display: "inline-block",
        padding: `${paddingY}px ${paddingX}px`,
        ...style,
      }}
    >
      <span
        aria-hidden="true"
        style={{
          position: "absolute",
          inset: 0,
          background: fill,
          borderRadius: radius,
          transform: `scaleX(${p})`,
          transformOrigin: originMap[origin],
        }}
      />
      <span style={{ position: "relative" }}>{children}</span>
    </span>
  );
};
