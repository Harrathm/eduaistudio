import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, FONTS, PANEL, RADIUS, SPRING, TEXT_SIZES, domainColor} from "../theme";

/**
 * LowerThird — شريط تعريف سفلي ينزلق من اليمين (RTL): اسم المفهوم/المصدر
 * مع سطر فرعي اختياري وأيقونة. يظهر بعد delay ويبقى حتى نهاية المشهد.
 *
 * v3.8.1 — `side` يتبع لغة الدرس (AGENTS.md §7): "right" افتراضياً للعربية،
 * و"left" للفرنسية/الإنجليزية (LTR) حيث تنقلب الأيقونة والحد الملوّن
 * وينزلق الشريط من اليسار.
 */
export const LowerThird: React.FC<{
  title: string;
  subtitle?: string;
  icon?: string;
  domain?: string;
  delay?: number;
  /** جهة الارتساء — "right" (RTL، افتراضي) أو "left" (LTR) */
  side?: "right" | "left";
}> = ({ title, subtitle, icon, domain, delay = 0, side = "right" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);
  const isLtr = side === "left";

  const slide = spring({ frame: frame - delay, fps, config: SPRING });
  const x = interpolate(slide, [0, 1], [isLtr ? -620 : 620, 0]);

  return (
    <div
      style={{
        position: "absolute",
        bottom: 96,
        ...(isLtr ? { left: 64 } : { right: 64 }),
        display: "flex",
        alignItems: "stretch",
        direction: isLtr ? "ltr" : "rtl",
        transform: `translateX(${x}px)`,
        opacity: Math.min(1, slide * 1.6),
      }}
    >
      {/* شريط التمييز الجانبي — على حافة الارتساء */}
      <div
        style={{
          width: 8,
          order: isLtr ? 0 : 1,
          borderRadius: isLtr ? `${RADIUS.s}px 0 0 ${RADIUS.s}px` : `0 ${RADIUS.s}px ${RADIUS.s}px 0`,
          background: accent,
        }}
      />
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 18,
          padding: `16px 28px`,
          background: PANEL.background,
          border: PANEL.border,
          ...(isLtr
            ? { borderLeft: "none", borderRadius: `0 ${RADIUS.m}px ${RADIUS.m}px 0` }
            : { borderRight: "none", borderRadius: `${RADIUS.m}px 0 0 ${RADIUS.m}px` }),
        }}
      >
        {icon ? <Icon name={icon} size={44} color={accent} delay={delay + 8} /> : null}
        <div style={{ display: "flex", flexDirection: "column", gap: 2 }}>
          <span
            style={{
              fontFamily: FONTS.heading,
              fontWeight: 700,
              fontSize: TEXT_SIZES.label,
              color: COLORS.text.primary,
              lineHeight: 1.2,
            }}
          >
            {title}
          </span>
          {subtitle ? (
            <span
              style={{
                fontFamily: FONTS.body,
                fontSize: 24,
                color: COLORS.text.secondary,
              }}
            >
              {subtitle}
            </span>
          ) : null}
        </div>
      </div>
    </div>
  );
};
