import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, FONTS, PANEL, RADIUS, SHADOW, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * ChapterCard — فاصل فصل كامل الشاشة: رقم كبير متوهج + العنوان + أيقونة
 * وخط تمييز بلون نطاق الفصل. استعمله عند الانتقال بين محاور الدرس.
 */
export const ChapterCard: React.FC<{
  /** رقم الفصل بصيغة نص: "01" */
  number: string;
  title: string;
  subtitle?: string;
  icon?: string;
  domain?: string;
}> = ({ number, title, subtitle, icon, domain }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);

  const numIn = spring({ frame, fps, config: SPRING });
  const titleIn = spring({ frame: frame - STAGGER, fps, config: SPRING });
  const lineIn = spring({ frame: frame - STAGGER * 2, fps, config: { ...SPRING, stiffness: 80 } });

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: 26,
        direction: "rtl",
      }}
    >
      <div style={{ position: "relative", display: "flex", alignItems: "center" }}>
        <div
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 800,
            fontSize: 300,
            lineHeight: 1,
            color: "transparent",
            WebkitTextStroke: `2px ${accent}55`,
            opacity: interpolateSpring(numIn),
            transform: `scale(${Math.max(numIn, 0.001)})`,
            position: "absolute",
          }}
        >
          {number}
        </div>
        <div
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 800,
            fontSize: 190,
            lineHeight: 1,
            color: accent,
            opacity: interpolateSpring(numIn),
          }}
        >
          {number}
        </div>
      </div>

      {icon ? <Icon name={icon} size={84} color={accent} delay={STAGGER} /> : null}

      <h2
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 700,
          fontSize: TEXT_SIZES.title,
          color: COLORS.text.primary,
          margin: 0,
          opacity: interpolateSpring(titleIn),
          transform: `translateY(${(1 - titleIn) * 22}px)`,
        }}
      >
        {title}
      </h2>

      <div
        style={{
          height: 5,
          width: 320,
          borderRadius: 4,
          background: accent,
          transform: `scaleX(${Math.max(lineIn, 0.001)})`,
        }}
      />

      {subtitle ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontSize: TEXT_SIZES.caption,
            color: COLORS.text.secondary,
            background: PANEL.background,
            border: PANEL.border,
            borderRadius: RADIUS.pill,
            padding: `10px 30px`,
            opacity: interpolateSpring(lineIn),
            boxShadow: SHADOW.card,
          }}
        >
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};

const interpolateSpring = (s: number) => Math.min(1, Math.max(0, s));
