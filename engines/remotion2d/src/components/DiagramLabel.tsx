import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SPRING, TEXT_SIZES, domainColor} from "../theme";

/**
 * DiagramLabel — تسمية مخطط موصولة بنقطة: نبضة عند النقطة، خط يُرسم نحو
 * التسمية، ثم بطاقة صغيرة تنبض. المكون الأساسي لكل التخطيطات التشريحية.
 *
 * x,y بنسب مئوية من الحاوية (0-100). side: جهة ظهور البطاقة انطلاقا من النقطة.
 */
export const DiagramLabel: React.FC<{
  /** موضع النقطة أفقياً % (من اليسار) */
  x: number;
  /** موضع النقطة عمودياً % (من الأعلى) */
  y: number;
  text: string;
  /** المصطلح الفرنسي يظهر أصغر تحت النص */
  term?: string;
  side?: "right" | "left";
  /** طول الخط الواصل px */
  linkLength?: number;
  domain?: string;
  delay?: number;
  /** Direction du texte dans la carte : "rtl" (défaut) ou "ltr" pour les leçons fr/en */
  dir?: "rtl" | "ltr";
}> = ({ x, y, text, term, side = "right", linkLength = 110, domain, delay = 0, dir = "rtl" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);
  const isLtr = dir === "ltr";

  const dotPop = spring({ frame: frame - delay, fps, config: { ...SPRING, stiffness: 300, mass: 0.4 } });
  const linkDraw = interpolate(frame - delay - DUR.micro, [0, DUR.short], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const cardIn = spring({ frame: frame - delay - DUR.short, fps, config: SPRING });

  return (
    <div style={{ position: "absolute", left: `${x}%`, top: `${y}%`, direction: dir }}>
      {/* النقطة */}
      <div
        style={{
          position: "absolute",
          width: 16,
          height: 16,
          marginLeft: -8,
          marginTop: -8,
          borderRadius: "50%",
          backgroundColor: accent,
          transform: `scale(${Math.max(dotPop, 0.001)})`,
        }}
      />

      {/* الخط الواصل */}
      <div
        style={{
          position: "absolute",
          top: -1,
          [side === "right" ? "left" : "right"]: 8,
          width: linkLength * linkDraw,
          height: 2,
          backgroundColor: `${accent}CC`,
          transformOrigin: side === "right" ? "left" : "right",
        }}
      />

      {/* بطاقة التسمية */}
      <div
        style={{
          position: "absolute",
          top: -34,
          [side === "right" ? "left" : "right"]: 8 + linkLength,
          minWidth: 170,
          maxWidth: 330,
          padding: "10px 18px",
          background: PANEL.background,
          border: PANEL.border,
          borderRight: `4px solid ${accent}`,
          borderRadius: RADIUS.m,
          transform: `translateY(${(1 - Math.max(cardIn, 0)) * 14}px)`,
          opacity: Math.min(1, Math.max(cardIn, 0) * 1.4),
        }}
      >
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 700,
            fontSize: TEXT_SIZES.caption - 2,
            color: COLORS.text.primary,
            lineHeight: 1.25,
            textAlign: isLtr ? "left" : "right",
          }}
        >
          {text}
        </div>
        {term ? (
          <div
            style={{
              fontFamily: FONTS.body,
              fontSize: 21,
              color: accent,
              direction: "ltr",
              textAlign: isLtr ? "left" : "right",
              marginTop: 2,
            }}
          >
            {term}
          </div>
        ) : null}
      </div>
    </div>
  );
};
