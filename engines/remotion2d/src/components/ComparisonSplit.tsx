import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, FONTS, SHADOW, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * ComparisonSplit — شاشة مقسومة لمقارنة بنيتين أو حالتين جنباً إلى جنب.
 * RTL: العنصر «أ» على اليمين (يُقرأ أولاً) و«ب» على اليسار.
 * كل جانب: عنوان + وصف قصير + أيقونة SVG اختيارية + لون نطاق مستقل.
 * الاختيار الأمثل: نطفة/بويضة، خصية قبل البلوغ/بعده، هواء شهيقي/زفيري.
 */
export const ComparisonSplit: React.FC<{
  a: { title: string; points: string[]; domain?: string; icon?: React.ReactNode };
  b: { title: string; points: string[]; domain?: string; icon?: React.ReactNode };
  vsLabel?: string;
  delay?: number;
  /** Délai absolu du côté b (images) — défaut: delay + STAGGER*3 (comportement historique) */
  delayB?: number;
  /** Direction de lecture : "rtl" (défaut historique) ou "ltr" (fr/en) */
  dir?: "rtl" | "ltr";
}> = ({ a, b, vsLabel = "مقابل", delay = 0, delayB, dir = "rtl" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const splitIn = spring({ frame: frame - delay, fps, config: SPRING });
  const aIn = spring({ frame: frame - delay - STAGGER * 2, fps, config: SPRING });
  const bIn = spring({ frame: frame - (delayB ?? delay + STAGGER * 3), fps, config: SPRING });

  const sides = [
    { data: a, anim: aIn, color: domainColor(a.domain) },
    { data: b, anim: bIn, color: domainColor(b.domain) },
  ];

  return (
    <div
      style={{
        display: "flex",
        direction: dir === "ltr" ? "ltr" : "rtl",
        width: "100%",
        gap: 0,
        fontFamily: FONTS.body,
        position: "relative",
      }}
    >
      {sides.map((side, idx) => {
        const isIn = side.anim;
        const color = side.color;
        return (
          <div
            key={idx}
            style={{
              flex: 1,
              padding: "36px 44px",
              background: COLORS.bg.raised,
              border: `1.5px solid ${color}55`,
              borderRadius: idx === 0 ? "24px 0 0 24px" : "0 24px 24px 0",
              opacity: interpolate(isIn, [0, 0.7], [0, 1]),
              transform: `translateX(${interpolate(isIn, [0, 1], [idx === 0 ? (dir === "ltr" ? -60 : 60) : dir === "ltr" ? 60 : -60, 0])}px)`,
            }}
          >
            {side.data.icon ? (
              <div
                style={{
                  display: "flex",
                  justifyContent: idx === 0 ? "flex-start" : "flex-end",
                  color,
                  marginBottom: 14,
                }}
              >
                {side.data.icon}
              </div>
            ) : null}
            <h2
              style={{
                fontFamily: FONTS.heading,
                fontWeight: 800,
                fontSize: TEXT_SIZES.subtitle,
                color: COLORS.text.primary,
                margin: "0 0 18px",
                textAlign: dir === "ltr" ? (idx === 0 ? "left" : "right") : idx === 0 ? "right" : "left",
              }}
            >
              {side.data.title}
            </h2>
            <ul style={{ listStyle: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: 14 }}>
              {side.data.points.map((pt, i) => (
                <li
                  key={i}
                  style={{
                    display: "flex",
                    gap: 12,
                    alignItems: "flex-start",
                    flexDirection: idx === 0 ? "row" : "row-reverse",
                    fontSize: TEXT_SIZES.caption,
                    lineHeight: 1.5,
                    color: COLORS.text.secondary,
                    opacity: interpolate(
                      spring({ frame: frame - delay - STAGGER * (4 + i), fps, config: SPRING }),
                      [0, 0.8],
                      [0, 1]
                    ),
                  }}
                >
                  <span
                    style={{
                      width: 10,
                      height: 10,
                      borderRadius: "50%",
                      background: color,
                      marginTop: 12,
                      flexShrink: 0,
                    }}
                  />
                  <span style={{ textAlign: idx === 0 ? "right" : "left" }}>{pt}</span>
                </li>
              ))}
            </ul>
          </div>
        );
      })}

      {/* شارة «مقابل» في المنتصف */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "50%",
          transform: `translate(-50%, -50%) scale(${interpolate(splitIn, [0, 1], [0.3, 1])})`,
          background: COLORS.bg.deep,
          border: `2px solid ${COLORS.panel.border}`,
          borderRadius: 999,
          padding: "12px 28px",
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: TEXT_SIZES.caption,
          color: COLORS.text.primary,
          boxShadow: SHADOW.card,
          opacity: interpolate(splitIn, [0.4, 1], [0, 1]),
        }}
      >
        {vsLabel}
      </div>
    </div>
  );
};
