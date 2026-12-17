import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, alpha } from "../theme";

/**
 * InsetVignette — inset circulaire avec vignette pour détails d'embryon.
 * Un cercle flou atténué autour d'un visuel réduit, utilisé pour mettre en
 * évidence une zone d'intérêt (ex. fentes branchiales) sans recourir à la 3D.
 * Aucune couleur ni durée en dur : tout provient de theme.ts.
 */
export const InsetVignette: React.FC<{
  /** Enfants à encadrer */
  children: React.ReactNode;
  /** Rayon du cercle vignette (px) */
  radius?: number;
  /** Flou de la vignette */
  blur?: number;
  /** Délai d'apparition (images) */
  delay?: number;
  /** Durée d'apparition (images) */
  duration?: number;
  /** Style CSS supplémentaire */
  style?: React.CSSProperties;
}> = ({ children, radius = 150, blur = 20, delay = 0, duration = DUR.micro, style }) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame - delay, [0, duration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const effectiveRadius = Math.max(1, radius);
  const effectiveBlur = Math.max(0, blur);

  return (
    <div
      style={{
        position: "relative",
        width: effectiveRadius * 2,
        height: effectiveRadius * 2,
        ...style,
      }}
    >
      <div
        style={{
          position: "absolute",
          width: "100%",
          height: "100%",
          borderRadius: "50%",
          background: alpha(COLORS.bg.surface, 0.8),
          filter: `blur(${effectiveBlur}px)`,
          opacity: interpolate(p, [0, 0.7], [0, 1]),
          transform: `scale(${interpolate(p, [0, 1], [0.8, 1])})`,
          transformOrigin: "center",
        }}
      />
      <div
        style={{
          position: "absolute",
          top: SPACING.s,
          left: SPACING.s,
          right: SPACING.s,
          bottom: SPACING.s,
          border: `1px solid ${alpha(COLORS.text.primary, 0.5)}`,
          borderRadius: RADIUS.s,
          background: COLORS.bg.deepest,
          overflow: "hidden",
        }}
      >
        {children}
      </div>
    </div>
  );
};