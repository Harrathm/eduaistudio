import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SHADOW, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * GeoTimeline — السجل الجيولوجي (Échelle des temps géologiques):
 * شريط أفقي مقسّم إلى حقب يُكشف تباعاً من الأقدم (يمين RTL) إلى الأحدث،
 * مع عمركل حقبة بملايين السنين. لكل حقبة أيقونة نطاق ومصطلح فرنسي.
 */
export const GeoTimeline: React.FC<{
  eras: { label: string; term?: string; myaStart?: string; myaEnd?: string; icon?: string }[];
  domain?: string;
  proportional?: boolean;
  delay?: number;
  rtl?: boolean;
}> = ({ eras, domain, proportional = false, delay = 0, rtl = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "geology");
  const items = eras.slice(0, 6);

  // الأعرض النسبية: متساوية افتراضياً — أو حسب رقم mya (الأقدم أوسع)
  const weights = proportional
    ? items.map((e) => Math.max(1, parseFloat(e.myaStart ?? "1") - parseFloat(e.myaEnd ?? "0")))
    : items.map(() => 1);
  const totalW = weights.reduce((a, b) => a + b, 0);

  let cursor = 0;
  const segs = items.map((e, i) => {
    const w = (weights[i] / totalW) * 100;
    const seg = { ...e, x: cursor, w };
    cursor += w;
    return seg;
  });

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: rtl ? "rtl" : "ltr", display: "flex", flexDirection: "column", justifyContent: "center", padding: "0 70px" }}>
      {/* محور المليون سنة — رأسه عند الأقدم */}
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 18 }}>
        <span style={{ fontFamily: FONTS.body, fontSize: 22, color: COLORS.text.muted, direction: "ltr" }}>
          {items[items.length - 1]?.myaEnd ?? "0"} Ma
        </span>
        <span style={{ fontFamily: FONTS.body, fontSize: 22, color: COLORS.text.muted, direction: "ltr" }}>
          {items[0]?.myaStart} Ma
        </span>
      </div>

      {/* شريط الحقب */}
      <div style={{ position: "relative", width: "100%", height: 150, display: "flex", direction: rtl ? "rtl" : "ltr" }}>
        {segs.map((s, i) => {
          const inS = spring({ frame: frame - delay - i * STAGGER, fps, config: SPRING });
          const lit = i % 2 === 0;
          return (
            <div
              key={i}
              style={{
                width: `${s.w}%`,
                marginRight: i > 0 && rtl ? 6 : 0,
                marginLeft: i > 0 && !rtl ? 6 : 0,
                transform: `scaleY(${Math.max(inS, 0.001)})`,
                transformOrigin: "bottom",
                background: lit ? alpha(accent, 0.22) : PANEL.background,
                border: `1.5px solid ${alpha(accent, 0.55)}`,
                borderRadius: RADIUS.m,
                boxShadow: SHADOW.card,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                gap: 6,
                padding: "8px 10px",
              }}
            >
              {s.icon ? <Icon name={s.icon} size={38} color={accent} static /> : null}
              <span style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: TEXT_SIZES.caption, color: COLORS.text.primary, textAlign: "center" }}>
                {s.label}
              </span>
              {s.term ? (
                <span style={{ fontFamily: FONTS.body, fontSize: 19, color: COLORS.text.muted, direction: "ltr" }}>
                  {s.term}
                </span>
              ) : null}
            </div>
          );
        })}
      </div>

      {/* أسهم تدفق الزمن */}
      <svg width="100%" height="70" viewBox="0 0 1920 70" style={{ position: "relative" }} preserveAspectRatio="none">
        <defs>
          <marker id="geoArrow" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
            <path d="M0,0 L9,4.5 L0,9 z" fill={alpha(accent, 0.9)} />
          </marker>
        </defs>
        {(() => {
          const draw = interpolate(frame - delay - DUR.short, [0, DUR.medium], [0, 1], {
            extrapolateLeft: "clamp",
            extrapolateRight: "clamp",
          });
          const x0 = rtl ? 1840 : 80;
          const x1 = rtl ? 80 + (1840 - 80) * (1 - draw) : 80 + (1840 - 80) * draw;
          return (
            <line x1={x0} y1={35} x2={x1} y2={35} stroke={alpha(accent, 0.9)} strokeWidth={3} markerEnd="url(#geoArrow)" strokeLinecap="round" />
          );
        })()}
      </svg>
    </div>
  );
};
