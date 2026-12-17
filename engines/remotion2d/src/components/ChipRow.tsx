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
 * ChipRow — rangée de puces (motif design v2 « chipRow »).
 * Une suite de pilules légères étiquetées, révélées l'une après l'autre avec
 * l'intervalle officiel STAGGER et un point d'accent par domaine. Aucun
 * halo, aucune ombre, aucun dégradé : aplats de la charte 2026 uniquement.
 * `dir` inverse l'ordre de lecture pour les leçons fr/en (LTR) — AGENTS.md §7.
 */
export const ChipRow: React.FC<{
  /** Étiquettes des puces (≤ 12 mots chacun recommandé) */
  chips: string[];
  /** Couleur d'accent du point devant chaque puce (domaine du thème) */
  domain?: string;
  /** Délai d'apparition de la première puce (images) */
  delay?: number;
  /** Délais absolus par puce (images) — surcharge le stagger uniforme quand fourni */
  delays?: number[];
  style?: React.CSSProperties;
  /** Espacement entre puces (px) */
  gap?: number;
  /** Direction de lecture : "rtl" (arabe, défaut) ou "ltr" (fr/en) */
  dir?: "rtl" | "ltr";
  /** Alignement de la rangée */
  align?: "center" | "left" | "right";
  /** Taille du texte (px) */
  size?: number;
}> = ({
  chips,
  domain,
  delay = 0,
  delays,
  style,
  gap = 16,
  dir = "rtl",
  align = "center",
  size = TEXT_SIZES.chip,
}) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);
  const isRtl = dir === "rtl";

  return (
    <div
      style={{
        display: "flex",
        flexDirection: isRtl ? "row-reverse" : "row",
        flexWrap: "wrap",
        alignItems: "center",
        justifyContent:
          align === "center"
            ? "center"
            : align === "left"
            ? "flex-start"
            : "flex-end",
        gap,
        ...style,
      }}
    >
      {chips.map((label, i) => {
        const local = frame - (delays?.[i] ?? delay + i * STAGGER);
        const inT = interpolate(local, [0, DUR.micro], [0, 1], {
          easing: EASING,
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        return (
          <div
            key={label}
            style={{
              display: "inline-flex",
              alignItems: "center",
              gap: SPACING.xs,
              padding: `${SPACING.xs}px ${SPACING.s}px`,
              background: COLORS.panel.fill,
              border: `1.5px solid ${COLORS.panel.border}`,
              borderRadius: RADIUS.pill,
              opacity: interpolate(inT, [0, 0.5], [0, 1]),
              transform: `translateY(${interpolate(inT, [0, 1], [12, 0])}px)`,
              fontFamily: FONTS.body,
              fontSize: size,
              color: COLORS.text.primary,
              whiteSpace: "nowrap",
            }}
          >
            <span
              style={{
                width: 8,
                height: 8,
                borderRadius: "50%",
                backgroundColor: accent,
                flexShrink: 0,
              }}
            />
            <span>{label}</span>
          </div>
        );
      })}
    </div>
  );
};
