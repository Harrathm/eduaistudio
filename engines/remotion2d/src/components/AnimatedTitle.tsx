import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, EASING, FONTS, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * AnimatedTitle — عنوان متحرك بانزلاق وارتداد خفيف، مع خط سفلي ينكسح
 * من اليمين (RTL) وعنوان فرعي متأخر. الاختيار الأمثل لافتتاح المشاهد.
 *
 * v3.8.1 — دعم دروس fr/en (AGENTS.md §7): `align="left"` يحاذي يساراً
 * والخط السفلي يُرسم من اليسار. `easing="expo"` يستبدل الارتداد بمنحنى
 * الثيم الوحيد ease-out-expo (بلا ارتداد) — إلزامي في الجينيريك.
 */
export const AnimatedTitle: React.FC<{
  title: string;
  subtitle?: string;
  /** alignment — "left" pour les leçons fr/en (LTR) */
  align?: "left" | "right" | "center";
  /** لون الخط السفلي والتوهج — يُمرر من نطاق المفهوم */
  domain?: string;
  /** حجم العنوان (px) — الافتراضي عنوان مشهد */
  size?: number;
  delay?: number;
  /** لون العنوان — الافتراضي أبيض، والكريمي في لوحات الجينيريك */
  color?: string;
  /** مسافة الصعود عند الدخول (px) — الافتراضي 42 */
  rise?: number;
  /** الخط السفلي (الافتراضي مفعّل) — عطّله حين يحمل المشهد ملفه الخاص به */
  underline?: boolean;
  /** منحنى الدخول: spring (التاريخي) أو expo (منحنى الثيم بلا ارتداد) */
  easing?: "spring" | "expo";
  /** مدة الدخول بالإطارات — تُستعمل مع easing="expo" */
  enterFrames?: number;
}> = ({
  title,
  subtitle,
  align = "center",
  domain,
  size = TEXT_SIZES.title,
  delay = 0,
  color = COLORS.text.primary,
  rise = 42,
  underline = true,
  easing = "spring",
  enterFrames = DUR.medium,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);

  const local = frame - delay;
  const isExpo = easing === "expo";

  const titleIn = isExpo
    ? interpolate(local, [0, enterFrames], [0, 1], {
        easing: EASING,
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : spring({ frame: local, fps, config: SPRING });

  const lineIn = isExpo
    ? interpolate(local, [enterFrames, enterFrames + DUR.micro], [0, 1], {
        easing: EASING,
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : interpolate(local, [DUR.short, DUR.medium], [0, 1], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      });

  const subIn = spring({ frame: local - STAGGER * 2, fps, config: SPRING });

  const isCenter = align === "center";
  const alignItems = isCenter ? "center" : align === "left" ? "flex-start" : "flex-end";
  const justifyContent = isCenter ? "center" : align === "left" ? "flex-start" : "flex-end";
  const textAlign = isCenter ? "center" : align === "left" ? "left" : "right";
  const underlineOrigin = isCenter ? "center" : align === "left" ? "left" : "right";

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems,
        justifyContent,
        gap: 18,
        textAlign,
      }}
    >
      <h1
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: size,
          margin: 0,
          color,
          transform: `translateY(${interpolate(titleIn, [0, 1], [rise, 0])}px)`,
          opacity: interpolate(titleIn, [0, 0.7], [0, 1]),
        }}
      >
        {title}
      </h1>

      {underline ? (
        <div
          style={{
            height: 5,
            width: size * 2.2,
            borderRadius: 4,
            background: COLORS.brand.primary,
            transform: `scaleX(${lineIn})`,
            transformOrigin: underlineOrigin,
          }}
        />
      ) : null}

      {subtitle ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: TEXT_SIZES.subtitle * 0.78,
            color: COLORS.text.secondary,
            transform: `translateY(${interpolate(subIn, [0, 1], [18, 0])}px)`,
            opacity: interpolate(subIn, [0, 0.8], [0, 1]),
            maxWidth: 1100,
          }}
        >
          {subtitle}
        </div>
      ) : null}
    </div>
  );
};
