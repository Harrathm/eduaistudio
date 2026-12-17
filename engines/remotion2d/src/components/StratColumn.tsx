import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, FONTS, PANEL, RADIUS, SHADOW, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * StratColumn — العمود الطبقي (Colonne stratigraphique): طبقات متراكبة
 * يُكشف عنها من الأسفل (الأقدم) إلى الأعلى (الأحدث)، مع تسمية كل طبقة
 * وعمرها، ومؤشر سطح عدم توافق عند الحاجة. الأعمق أسفل دائماً.
 */
export const StratColumn: React.FC<{
  layers: { label: string; age?: string; icon?: string }[];
  unconformityBelow?: number;
  domain?: string;
  delay?: number;
  rtl?: boolean;
}> = ({ layers, unconformityBelow, domain, delay = 0, rtl = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "geology");
  const items = layers.slice(0, 7);
  const H = Math.min(96, Math.floor(560 / Math.max(items.length, 1)));

  // الترتيب: العنصر الأول في المصفوفة هو الأقدم — مع column-reverse يرقد
  // أسفل العمود ويُكشف أولاً، والأحدث يعلوه أخيراً (قراءة جيولوجية صحيحة)
  const order = items.map((_, i) => i);

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: rtl ? "rtl" : "ltr", display: "flex", alignItems: "center", justifyContent: "center", gap: 60 }}>
      {/* العمود */}
      <div style={{ display: "flex", flexDirection: "column-reverse", alignItems: "stretch", width: 380 }}>
        {order.map((idx, revealStep) => {
          const layer = items[idx];
          const inS = spring({ frame: frame - delay - revealStep * STAGGER, fps, config: SPRING });
          const lit = idx % 2 === 0;
          const showUnconf = unconformityBelow === idx;
          return (
            <React.Fragment key={idx}>
              {showUnconf ? (
                <div
                  style={{
                    height: 14,
                    marginBottom: 8,
                    marginTop: 8,
                    transform: `scaleX(${Math.max(inS, 0.001)})`,
                    borderBottom: `3px dashed ${alpha(accent, 0.95)}`,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                  }}
                >
                  <span style={{ fontFamily: FONTS.body, fontSize: 18, color: accent, background: PANEL.background, padding: "0 10px", borderRadius: RADIUS.s }}>
                    سطح عدم توافق
                  </span>
                </div>
              ) : null}
              <div
                style={{
                  height: H,
                  marginBottom: 6,
                  transform: `translateX(${(1 - Math.max(inS, 0.001)) * (rtl ? -60 : 60)}px)`,
                  opacity: Math.max(inS, 0.001),
                  background: lit ? alpha(accent, 0.26) : alpha(COLORS.brand.primary, 0.1),
                  border: `1.5px solid ${alpha(accent, 0.6)}`,
                  borderRadius: RADIUS.m,
                  boxShadow: SHADOW.card,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  padding: "0 22px",
                  gap: 12,
                }}
              >
                <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.caption - 2, color: COLORS.text.primary }}>
                  {layer.label}
                </span>
                {layer.icon ? <Icon name={layer.icon} size={34} color={accent} static /> : null}
              </div>
            </React.Fragment>
          );
        })}
      </div>

      {/* محور الأعمار الجانبي — الأقدم أسفل */}
      <div style={{ display: "flex", flexDirection: "column-reverse", justifyContent: "space-between", height: items.length * (H + 6), padding: "0 4px" }}>
        {order.map((idx) => (
          <span key={`age${idx}`} style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted, direction: "ltr", minHeight: H, display: "flex", alignItems: "center" }}>
            {items[idx].age ?? ""}
          </span>
        ))}
      </div>

      {/* سهم الزمن الجيولوجي */}
      <div style={{ position: "absolute", left: rtl ? 46 : undefined, right: rtl ? undefined : 46, bottom: 120, display: "flex", flexDirection: "column", alignItems: "center", gap: 8 }}>
        <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: 21, color: COLORS.text.muted }}>
          الأحدث
        </span>
        <div style={{ width: 3, height: 130, background: alpha(accent, 0.9), borderRadius: 2 }} />
        <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: 21, color: COLORS.text.muted }}>
          الأقدم
        </span>
      </div>
    </div>
  );
};
