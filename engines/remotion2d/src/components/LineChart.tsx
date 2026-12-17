import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import {COLORS, DUR, FONTS, domainColor} from "../theme";

/**
 * LineChart — مخطط خطي متحرك يُرسم تدريجياً (stroke-dashoffset) مع نقاط
 * وومضات عند القيم القصوى. لظواهر التغير الزمني: الدورة الهرمونية الشهرية،
 * منحنى الحرارة، تطور تركيز هرمون في الدم.
 */
export const LineChart: React.FC<{
  points: { x: string; y: number }[];
  maxValue?: number;
  domain?: string;
  width?: number;
  height?: number;
  threshold?: { value: number; label?: string };
  delay?: number;
}> = ({
  points,
  maxValue,
  domain = "hormone",
  width = 1280,
  height = 560,
  threshold,
  delay = 0,
}) => {
  const frame = useCurrentFrame();
  const accent = domainColor(domain);

  const max = maxValue ?? Math.max(...points.map((p) => p.y)) * 1.15;
  const padX = 110;
  const padY = 70;
  const innerW = width - padX * 2;
  const innerH = height - padY * 2;

  // RTL: النقطة الأولى في أقصى اليمين وتتقدم يساراً
  const coords = points.map((p, i) => ({
    ...p,
    cx: padX + innerW - (i / Math.max(points.length - 1, 1)) * innerW,
    cy: padY + innerH - (p.y / max) * innerH,
  }));

  const path = coords
    .map((c, i) => `${i === 0 ? "M" : "L"} ${c.cx.toFixed(1)} ${c.cy.toFixed(1)}`)
    .join(" ");
  const drawDuration = DUR.long * 2; // ~3 ثوانٍ رسم
  const progress = interpolate(frame - delay, [0, drawDuration], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const approxLen = innerW * 1.35;

  return (
    <div style={{ direction: "rtl", fontFamily: FONTS.body }}>
      <svg width={width} height={height} viewBox={`0 0 ${width} ${height}`}>
        {/* شبكة أفقية */}
        {[0.25, 0.5, 0.75, 1].map((g) => (
          <line
            key={g}
            x1={padX}
            x2={width - padX}
            y1={padY + innerH - g * innerH}
            y2={padY + innerH - g * innerH}
            stroke={COLORS.bg.grid}
            strokeWidth={1.5}
          />
        ))}

        {/* خط العتبة (إن وجد): مثل عتبة الإباضة */}
        {threshold ? (
          <g>
            <line
              x1={padX}
              x2={width - padX}
              y1={padY + innerH - (threshold.value / max) * innerH}
              y2={padY + innerH - (threshold.value / max) * innerH}
              stroke={COLORS.state.warning}
              strokeWidth={2.5}
              strokeDasharray="10 8"
            />
            {threshold.label ? (
              <text
                x={width - padX}
                y={padY + innerH - (threshold.value / max) * innerH - 12}
                fill={COLORS.state.warning}
                fontSize={24}
                textAnchor="end"
                fontFamily={FONTS.body}
              >
                {threshold.label}
              </text>
            ) : null}
          </g>
        ) : null}

        {/* المنحنى: يُرسم تدريجياً */}
        <path
          d={path}
          fill="none"
          stroke={accent}
          strokeWidth={6}
          strokeLinecap="round"
          strokeDasharray={approxLen}
          strokeDashoffset={approxLen * (1 - progress)}
        />

        {/* النقاط والقيم */}
        {coords.map((c, i) => {
          const pointIn = interpolate(
            progress,
            [i / Math.max(points.length - 1, 1), (i + 0.5) / Math.max(points.length - 1, 1)],
            [0, 1],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          );
          return (
            <g key={i} opacity={pointIn}>
              <circle cx={c.cx} cy={c.cy} r={9 * pointIn} fill={COLORS.bg.deep} stroke={accent} strokeWidth={4} />
              <text
                x={c.cx}
                y={c.cy - 20}
                fill={COLORS.text.primary}
                fontSize={26}
                fontWeight={700}
                textAnchor="middle"
                fontFamily={FONTS.body}
              >
                {c.y}
              </text>
              <text
                x={c.cx}
                y={height - 24}
                fill={COLORS.text.muted}
                fontSize={24}
                textAnchor="middle"
                fontFamily={FONTS.body}
              >
                {c.x}
              </text>
            </g>
          );
        })}
      </svg>
    </div>
  );
};
