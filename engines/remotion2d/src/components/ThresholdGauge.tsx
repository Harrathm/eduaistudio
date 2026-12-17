import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, FONTS, SPACING, TEXT_SIZES, domainColor } from "../theme";

/**
 * ThresholdGauge — jauge verticale animée pour les seuils et mesures
 * (35 °C scrotal, pH, volumes…). Primitive motion v3.9 : le remplissage
 * monte une seule fois (ease-out-expo), trait pointillé au seuil critique.
 */
export const ThresholdGauge: React.FC<{
  label: string;
  value: number;
  min: number;
  max: number;
  unit?: string;
  /** valeur du seuil critique (trait pointillé) */
  threshold?: number;
  domain?: string;
  delay?: number;
  height?: number;
  decimals?: number;
  style?: React.CSSProperties;
}> = ({
  label,
  value,
  min,
  max,
  unit = "",
  threshold,
  domain,
  delay = 0,
  height = 240,
  decimals = 0,
  style,
}) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);
  const p = interpolate(frame, [delay, delay + DUR.long], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const frac = Math.max(0, Math.min(1, (value - min) / (max - min)));
  const shown = min + (value - min) * p;
  const thrFrac =
    threshold !== undefined ? Math.max(0, Math.min(1, (threshold - min) / (max - min))) : null;
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: SPACING.s,
        fontFamily: FONTS.body,
        ...style,
      }}
    >
      <div
        style={{
          color: COLORS.text.primary,
          fontSize: TEXT_SIZES.label,
          fontWeight: 700,
          textAlign: "center",
        }}
      >
        {shown.toFixed(decimals)}
        {unit ? <span style={{ color: accent }}> {unit}</span> : null}
      </div>
      <div
        style={{
          position: "relative",
          width: 30,
          height,
          borderRadius: 15,
          background: COLORS.panel.fill,
          border: `1.5px solid ${COLORS.panel.border}`,
          overflow: "hidden",
        }}
      >
        <div
          style={{
            position: "absolute",
            bottom: 0,
            left: 0,
            right: 0,
            height: `${frac * p * 100}%`,
            background: accent,
          }}
        />
        {thrFrac !== null ? (
          <div
            style={{
              position: "absolute",
              left: -4,
              right: -4,
              bottom: `${thrFrac * 100}%`,
              borderTop: `3px dashed ${COLORS.text.primary}`,
            }}
          />
        ) : null}
      </div>
      <div
        style={{
          color: COLORS.text.secondary,
          fontSize: TEXT_SIZES.caption,
          fontWeight: 600,
          textAlign: "center",
          maxWidth: 180,
          lineHeight: 1.4,
        }}
      >
        {label}
      </div>
    </div>
  );
};
