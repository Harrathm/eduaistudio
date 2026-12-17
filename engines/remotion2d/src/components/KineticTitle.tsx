import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES } from "../theme";

/**
 * KineticTitle — titre construit mot à mot (cascade officielle STAGGER),
 * filet orange tracé après le dernier mot. Primitive motion v3.9 pour les
 * titres de section ; préférer AnimatedTitle pour les titres simples.
 */
export const KineticTitle: React.FC<{
  title: string;
  align?: "left" | "center" | "right";
  color?: string;
  size?: number;
  delay?: number;
  wordStagger?: number;
  underline?: boolean;
  dir?: "ltr" | "rtl";
  style?: React.CSSProperties;
}> = ({
  title,
  align = "center",
  color = COLORS.text.primary,
  size = TEXT_SIZES.title,
  delay = 0,
  wordStagger = STAGGER,
  underline = true,
  dir = "ltr",
  style,
}) => {
  const frame = useCurrentFrame();
  const words = title.split(/\s+/).filter(Boolean);
  const lastAt = delay + Math.max(0, words.length - 1) * wordStagger;
  const lineP = interpolate(frame, [lastAt + DUR.micro, lastAt + DUR.micro * 2], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: align === "center" ? "center" : align === "right" ? "flex-end" : "flex-start",
        fontFamily: FONTS.heading,
        ...style,
      }}
    >
      <div
        style={{
          display: "flex",
          flexDirection: dir === "rtl" ? "row-reverse" : "row",
          flexWrap: "wrap",
          gap: `${SPACING.s}px`,
          justifyContent: align === "center" ? "center" : align === "right" ? "flex-end" : "flex-start",
          color,
          fontSize: size,
          fontWeight: 700,
          lineHeight: 1.25,
        }}
      >
        {words.map((word, i) => {
          const at = delay + i * wordStagger;
          const p = interpolate(frame, [at, at + DUR.micro], [0, 1], {
            easing: EASING,
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
          return (
            <span
              key={`${word}-${i}`}
              style={{
                opacity: p,
                transform: `translateY(${(1 - p) * 18}px)`,
                whiteSpace: "nowrap",
              }}
            >
              {word}
            </span>
          );
        })}
      </div>
      {underline ? (
        <div
          style={{
            marginTop: SPACING.s,
            height: 5,
            borderRadius: 3,
            background: COLORS.brand.primary,
            width: `${lineP * 100}%`,
            maxWidth: 420,
            alignSelf: align === "center" ? "center" : align === "right" ? "flex-end" : "flex-start",
          }}
        />
      ) : null}
    </div>
  );
};
