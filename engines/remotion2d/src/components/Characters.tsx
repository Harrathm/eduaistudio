import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import type { CSSProperties } from "react";
import { COLORS, DUR, EASING, FONTS, SPACING, alpha, RADIUS } from "../theme";

const RADIUS_P = RADIUS.m;

/**
 * Characters — duo stylisé (motif design v2 « characters »).
 * Deux silhouettes de personne (cercle + corps) dessinées en aplat, côte à côte,
 * avec un petit écart d'apparition (stagger). Aucune image, aucune ombre, aucun
 * halo — aplats charte 2026 uniquement. Destiné au cluster latéral des accroches
 * (duo enseignante-élève).
 */
export const Characters: React.FC<{
  /** Délai d'apparition du premier personnage (images) */
  delay?: number;
  /** Écart entre les deux personnages (images) */
  stagger?: number;
  /** Taille globale (px) */
  size?: number;
  /** Style CSS supplémentaire (positionnement latéral, etc.) */
  style?: CSSProperties;
}> = ({ delay = 0, stagger = 8, size = 110, style }) => {
  const frame = useCurrentFrame();
  const accent = COLORS.brand.primary; // Orange 100 — détail (écharpe / col)

  const person = (index: number, offsetX: number) => {
    const at = delay + index * stagger;
    const p = interpolate(frame - at, [0, DUR.micro], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });

    return (
      <div
        key={index}
        style={{
          position: "relative",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          opacity: interpolate(p, [0, 0.5], [0, 1]),
          transform: `translateX(${interpolate(p, [0, 1], [offsetX + 24, offsetX])}px)`,
        }}
      >
        {/* Tête */}
        <div
          style={{
            width: size * 0.34,
            height: size * 0.34,
            borderRadius: "50%",
            background: alpha(COLORS.text.primary, 0.9),
            marginBottom: size * 0.06,
          }}
        />
        {/* Corps */}
        <div
          style={{
            width: size * 0.62,
            height: size * 0.52,
            borderRadius: RADIUS_P,
            background: COLORS.bg.surface,
            border: `1.5px solid ${COLORS.panel.border}`,
            position: "relative",
          }}
        >
          {/* Détail accent (écharpe / col) sur le second personnage uniquement */}
          {index === 1 && (
            <div
              style={{
                position: "absolute",
                top: size * 0.08,
                left: "50%",
                width: size * 0.34,
                height: size * 0.14,
                background: accent,
                borderRadius: `${RADIUS_P} ${RADIUS_P} 0 0`,
                transform: "translateX(-50%)",
              }}
            />
          )}
        </div>
      </div>
    );
  };

  return (
    <div
      style={{
        display: "flex",
        gap: SPACING.m,
        alignItems: "center",
        ...style,
      }}
    >
      {person(0, 0)}
      {person(1, size * 0.75)}
    </div>
  );
};
