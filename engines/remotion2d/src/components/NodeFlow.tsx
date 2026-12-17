import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor } from "../theme";

/**
 * NodeFlow — suite de stations numérotées qui s'activent l'une après l'autre
 * au rythme de la voix off (pattern « trajet » généralisé de Manim S10).
 * Primitive motion v3.9 : activation unique ease-out-expo, aucun rebond,
 * aucune boucle. `delays` surcharge le stagger uniforme (onsets calculés
 * depuis voice.json : round((débutMot − 0,5) × fps)).
 */
export const NodeFlow: React.FC<{
  steps: { label: string; sub?: string }[];
  domain?: string;
  delay?: number;
  /** onsets absolus par station (images) — surcharge le stagger */
  delays?: number[];
  /** sens de lecture : "ltr" (fr/en, défaut) ou "rtl" (arabe) */
  dir?: "ltr" | "rtl";
  nodeSize?: number;
  style?: React.CSSProperties;
}> = ({ steps, domain, delay = 0, delays, dir = "ltr", nodeSize = 92, style }) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);
  const at = (i: number) => delays?.[i] ?? delay + i * STAGGER;
  const prog = (i: number) =>
    interpolate(frame, [at(i), at(i) + DUR.micro], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  return (
    <div
      style={{
        display: "flex",
        flexDirection: dir === "rtl" ? "row-reverse" : "row",
        alignItems: "flex-start",
        justifyContent: "center",
        width: "100%",
        gap: 0,
        fontFamily: FONTS.body,
        ...style,
      }}
    >
      {steps.map((step, i) => {
        const p = prog(i);
        const linkP = i < steps.length - 1 ? prog(i + 1) : 0;
        return (
          <React.Fragment key={step.label}>
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: SPACING.s,
                opacity: p,
                transform: `translateY(${(1 - p) * 16}px)`,
                minWidth: Math.max(nodeSize * 1.9, 170),
              }}
            >
              <div
                style={{
                  width: nodeSize,
                  height: nodeSize,
                  borderRadius: "50%",
                  border: `3px solid ${accent}`,
                  background: COLORS.bg.raised,
                  color: COLORS.text.primary,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONTS.heading,
                  fontSize: TEXT_SIZES.subtitle,
                  fontWeight: 700,
                }}
              >
                {i + 1}
              </div>
              <div style={{ textAlign: "center", maxWidth: nodeSize * 1.9 }}>
                <div
                  style={{
                    color: COLORS.text.primary,
                    fontSize: TEXT_SIZES.label,
                    fontWeight: 600,
                    lineHeight: 1.3,
                  }}
                >
                  {step.label}
                </div>
                {step.sub ? (
                  <div
                    style={{
                      color: COLORS.text.secondary,
                      fontSize: TEXT_SIZES.caption,
                      lineHeight: 1.4,
                      marginTop: SPACING.xs,
                    }}
                  >
                    {step.sub}
                  </div>
                ) : null}
              </div>
            </div>
            {i < steps.length - 1 ? (
              <div
                style={{
                  flex: 1,
                  minWidth: 36,
                  height: 4,
                  marginTop: nodeSize / 2 - 2,
                  background: accent,
                  opacity: linkP,
                  borderRadius: 2,
                }}
              />
            ) : null}
          </React.Fragment>
        );
      })}
    </div>
  );
};
