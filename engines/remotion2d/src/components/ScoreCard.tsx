import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import {
  COLORS,
  DUR,
  EASING,
  FONTS,
  RADIUS,
  SPACING,
  STAGGER,
  TEXT_SIZES,
  domainColor,
} from "../theme";

/**
 * ScoreCard — carte de résultat / récapitulatif (motif design v2 « scoreCard »).
 * Panneau opaque Navy 85 bordé Navy 65, titre et liste de points avec puce
 * d'accent et chiffre-clé en Orange 100. Révélation ordonnée, pose stable,
 * aucun effet élastique ni halo (charte 2026 · anti-slop v3.8).
 * Conforme au plan 5 (synthèse) du storyboard de marque.
 */
export const ScoreCard: React.FC<{
  /** Titre de la carte */
  title: string;
  /** Points du récapitulatif (optionnellement avec une valeur / chiffre-clé) */
  points: Array<{ label: string; value?: string; domain?: string }>;
  /** Couleur d'accent par défaut des puces et des valeurs */
  domain?: string;
  /** Délai avant la première apparition (images) */
  delay?: number;
  /** Espacement vertical entre points (px) */
  gap?: number;
}> = ({ title, points, domain, delay = 0, gap = 20 }) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);

  return (
    <div
      style={{
        display: "inline-flex",
        flexDirection: "column",
        alignItems: "center",
        gap: SPACING.m,
        padding: `${SPACING.l}px ${SPACING.xl}px`,
        background: COLORS.bg.surface,
        border: `1.5px solid ${COLORS.panel.border}`,
        borderRadius: RADIUS.l,
        color: COLORS.text.primary,
        fontFamily: FONTS.body,
      }}
    >
      <div
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: TEXT_SIZES.title,
          color: COLORS.text.primary,
          textAlign: "center",
          margin: 0,
        }}
      >
        {title}
      </div>
      <div style={{ display: "flex", flexDirection: "column", gap }}>
        {points.map((point, i) => {
          const local = frame - delay - i * STAGGER;
          const inT = interpolate(local, [0, DUR.micro], [0, 1], {
            easing: EASING,
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
          const pointAccent = domainColor(point.domain);
          return (
            <div
              key={point.label}
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.s,
                opacity: interpolate(inT, [0, 0.5], [0, 1]),
                transform: `translateX(${interpolate(inT, [0, 1], [-14, 0])}px)`,
                fontSize: TEXT_SIZES.label,
              }}
            >
              <span
                style={{
                  width: 10,
                  height: 10,
                  borderRadius: "50%",
                  backgroundColor: pointAccent,
                  flexShrink: 0,
                }}
              />
              <span style={{ color: COLORS.text.secondary }}>{point.label}</span>
              {point.value ? (
                <span
                  style={{
                    marginLeft: "auto",
                    fontWeight: 700,
                    color: COLORS.brand.primary,
                  }}
                >
                  {point.value}
                </span>
              ) : null}
            </div>
          );
        })}
      </div>
    </div>
  );
};
