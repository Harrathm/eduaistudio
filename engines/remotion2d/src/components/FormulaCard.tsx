import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SHADOW, SPRING, TEXT_SIZES, domainColor} from "../theme";

/**
 * FormulaCard — بطاقة معادلة/قانون تُكشف انكشافاً عمودياً (clip-reveal)
 * مع شرح اختياري أسفلها. للصيغ البسيطة المعروضة نصياً؛ الرموز المعقدة → Manim.
 */
export const FormulaCard: React.FC<{
  /** الصيغة — قد تتضمن عناصر React مثل <sub>/<sup> */
  formula: React.ReactNode;
  caption?: string;
  domain?: string;
  delay?: number;
}> = ({ formula, caption, domain, delay = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);

  const reveal = spring({
    frame: frame - delay,
    fps,
    config: { ...SPRING, stiffness: 90 },
  });
  const capIn = spring({ frame: frame - delay - DUR.micro * 2, fps, config: SPRING });
  const r = Math.max(reveal, 0.001);

  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18, direction: "rtl" }}>
      <div
        style={{
          overflow: "hidden",
          borderRadius: RADIUS.l,
          padding: 0,
          background: PANEL.background,
          border: PANEL.border,
          boxShadow: SHADOW.card,
        }}
      >
        <div
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            minWidth: 560,
            padding: `34px 56px`,
            transform: `translateY(${(1 - r) * 100}%)`,
            opacity: Math.min(1, r * 1.3),
          }}
        >
          <div
            style={{
              fontFamily: FONTS.heading,
              fontWeight: 700,
              fontSize: TEXT_SIZES.subtitle,
              color: COLORS.text.primary,
              direction: "ltr",
              textAlign: "center",
              letterSpacing: "0.02em",
            }}
          >
            {formula}
          </div>
        </div>
        <div
          style={{
            height: 5,
            background: COLORS.brand.primary,
            transform: `scaleX(${r})`,
            transformOrigin: "right",
          }}
        />
      </div>
      {caption ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontSize: TEXT_SIZES.caption,
            color: COLORS.text.secondary,
            opacity: Math.min(1, Math.max(capIn, 0) * 1.4),
          }}
        >
          {caption}
        </div>
      ) : null}
    </div>
  );
};
