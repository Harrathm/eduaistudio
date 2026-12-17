import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, SPRING} from "../theme";

/**
 * SmartArrow — سهم يُرسم رسماً (draw-on) في الاتجاه المطلوب مع رأس ينبض
 * عند الوصول، وتسمية اختيارية تحت منتصفه.
 * الاتجاه الافتراضي "left" لأن التسلسل الزمني RTL.
 */
export const SmartArrow: React.FC<{
  direction?: "left" | "right" | "up" | "down";
  /** طول السهم px */
  length?: number;
  color?: string;
  thickness?: number;
  delay?: number;
  label?: string;
  dashed?: boolean;
}> = ({
  direction = "left",
  length = 220,
  color = COLORS.brand.primary,
  thickness = 4,
  delay = 0,
  label,
  dashed = false,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const draw = interpolate(frame - delay, [0, DUR.medium], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const headPop = spring({
    frame: frame - delay - DUR.medium,
    fps,
    config: { ...SPRING, stiffness: 300, mass: 0.4 },
  });

  const head = length * 0.16 + 8;
  const vertical = direction === "up" || direction === "down";

  // بناء المسار حسب الاتجاه — من نقطة البداية إلى النهاية
  let linePath: string;
  let headPath: string;
  const h = 48;
  const w = vertical ? 48 : length;

  if (direction === "left") {
    const cy = h / 2;
    const x0 = length;
    const x1 = head;
    linePath = `M ${x0} ${cy} L ${x1} ${cy}`;
    headPath = `M ${x1} ${cy} L ${x1 + head} ${cy - head * 0.55} M ${x1} ${cy} L ${x1 + head} ${cy + head * 0.55}`;
  } else if (direction === "right") {
    const cy = h / 2;
    const x0 = 0;
    const x1 = length - head;
    linePath = `M ${x0} ${cy} L ${x1} ${cy}`;
    headPath = `M ${x1} ${cy} L ${x1 - head} ${cy - head * 0.55} M ${x1} ${cy} L ${x1 - head} ${cy + head * 0.55}`;
  } else if (direction === "up") {
    const cx = w / 2;
    const y0 = h;
    const y1 = head;
    linePath = `M ${cx} ${y0} L ${cx} ${y1}`;
    headPath = `M ${cx} ${y1} L ${cx + head * 0.55} ${y1 + head} M ${cx} ${y1} L ${cx - head * 0.55} ${y1 + head}`;
  } else {
    const cx = w / 2;
    const y0 = 0;
    const y1 = h - head;
    linePath = `M ${cx} ${y0} L ${cx} ${y1}`;
    headPath = `M ${cx} ${y1} L ${cx + head * 0.55} ${y1 - head} M ${cx} ${y1} L ${cx - head * 0.55} ${y1 - head}`;
  }

  const svgW = vertical ? 48 : length;
  const svgH = vertical ? length : 48;

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 8,
        direction: "rtl",
      }}
    >
      <svg width={svgW} height={svgH} viewBox={`0 0 ${svgW} ${svgH}`} style={{ overflow: "visible" }}>
        <path
          d={linePath}
          stroke={color}
          strokeWidth={thickness}
          strokeLinecap="round"
          fill="none"
          pathLength={1}
          strokeDasharray={dashed ? "0.08 0.05" : "1"}
          strokeDashoffset={dashed ? 0 : 1 - draw}
        />
        <path
          d={headPath}
          stroke={color}
          strokeWidth={thickness + 1}
          strokeLinecap="round"
          strokeLinejoin="round"
          fill="none"
          pathLength={1}
          strokeDasharray="1"
          strokeDashoffset={1 - Math.max(0, Math.min(1, headPop))}
        />
      </svg>
      {label ? (
        <span
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: 24,
            color: COLORS.text.secondary,
            opacity: draw > 0.8 ? 1 : 0,
          }}
        >
          {label}
        </span>
      ) : null}
    </div>
  );
};
