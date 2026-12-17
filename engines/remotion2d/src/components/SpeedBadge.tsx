import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { SCIENCE_LAB } from "../theme";

/**
 * SpeedBadge — pastille mono de vitesse du profil Science Lab (« ×8 »).
 *
 * Le style impose un badge de vitesse en pastille monospace sur tout
 * time-lapse : les rampes de vitesse ne s'appliquent qu'au footage réel
 * portant ce badge. Fondu simple en 6 images, aucune pulsation (anti-slop
 * v3.8). À placer en angle de plan pendant l'accélération.
 */
export const SpeedBadge: React.FC<{
  /** Facteur d'accélération affiché (défaut ×8) */
  factor?: number;
  /** Texte alternatif de la pastille */
  label?: string;
  /** Délai d'entrée en images */
  delay?: number;
}> = ({ factor = 8, label, delay = 0 }) => {
  const frame = useCurrentFrame();
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;

  const opacity = interpolate(frame - delay, [0, SCIENCE_LAB.motion.signatureFrames.labelFade], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: 8,
        padding: "6px 16px",
        borderRadius: SCIENCE_LAB.radius.pill,
        background: C.surface.raised,
        border: `1.5px solid ${C.support}`,
        fontFamily: F.label,
        fontWeight: 700,
        fontSize: SCIENCE_LAB.sizes.chip,
        letterSpacing: "0.04em",
        color: C.ink,
        direction: "ltr",
        opacity,
      }}
    >
      {label ?? `×${factor}`}
    </div>
  );
};
