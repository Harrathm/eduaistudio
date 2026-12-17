import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, SHADOW, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * CounterStat — عدّاد رقمي متصاعد (مثل: عدد النطائف اليومي) مع وحدة ووسم
 * وتوهج بلون النطاق. مثالي لمشاهد الـ Hook والحقائق المذهلة.
 */
export const CounterStat: React.FC<{
  /** القيمة النهائية */
  to: number;
  from?: number;
  /** عدد الخانات العشرية */
  decimals?: number;
  suffix?: string;
  prefix?: string;
  label?: string;
  domain?: string;
  /** إطارات اكتمال العد — الافتراضي 45 إطاراً (1.5 ث) */
  countFrames?: number;
  delay?: number;
  /**
   * فصل الآلاف في الرقم — الافتراضي مفعّل (1 959). مرّر false للسنة
   * الميلادية أو الرمز الذي يُقرأ متصلاً (v3.8.1).
   */
  groupThousands?: boolean;
}> = ({
  to,
  from = 0,
  decimals = 0,
  suffix,
  prefix,
  label,
  domain,
  countFrames = 45,
  delay = 0,
  groupThousands = true,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);

  const ease = spring({
    frame: frame - delay,
    fps,
    config: { ...SPRING, stiffness: 60, damping: 200 },
  });
  const value = from + (to - from) * ease;
  const labelIn = spring({ frame: frame - delay - DUR.short - STAGGER, fps, config: SPRING });

  const formatted = value.toLocaleString("en-US", {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
    useGrouping: groupThousands,
  });

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 10,
        direction: "rtl",
      }}
    >
      <div
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: TEXT_SIZES.hero,
          lineHeight: 1.05,
          color: COLORS.text.primary,
        }}
      >
        {prefix}
        {formatted}
        {suffix ? (
          <span style={{ fontSize: TEXT_SIZES.hero * 0.5, color: accent, marginRight: 14 }}>{suffix}</span>
        ) : null}
      </div>
      {label ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: TEXT_SIZES.subtitle * 0.7,
            color: COLORS.text.secondary,
            background: `${accent}14`,
            border: `1px solid ${accent}44`,
            borderRadius: 999,
            padding: "8px 28px",
            opacity: Math.min(1, Math.max(labelIn, 0) * 1.4),
            transform: `translateY(${(1 - Math.max(labelIn, 0)) * 16}px)`,
            boxShadow: SHADOW.card,
          }}
        >
          {label}
        </div>
      ) : null}
    </div>
  );
};

export default CounterStat;
