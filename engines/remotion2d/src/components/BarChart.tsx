import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, FONTS, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * BarChart — مخطط أعمدة أفقي متحرك (RTL: الأعمدة تنمو من اليمين إلى اليسار).
 * الاختيار الأمثل للمقارنات الكمية في SVT (تركيز هرمون، أعداد، معدلات).
 * لا يزيد عن 5 أعمدة (قاعدة الحمل المعرفي) — قسّم البيانات إن زادت.
 */
export const BarChart: React.FC<{
  data: { label: string; value: number; unit?: string }[];
  maxValue?: number;
  domain?: string;
  height?: number;
  showValues?: boolean;
  delay?: number;
}> = ({
  data,
  maxValue,
  domain = "biology",
  height = 640,
  showValues = true,
  delay = 0,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);
  const max = maxValue ?? Math.max(...data.map((d) => d.value)) * 1.15;
  const barHeight = Math.min(84, (height - 80) / data.length - 18);

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: 18,
        width: "100%",
        direction: "rtl",
        fontFamily: FONTS.body,
      }}
    >
      {data.map((d, i) => {
        const barIn = spring({
          frame: frame - delay - i * STAGGER,
          fps,
          config: SPRING,
        });
        const widthPct = (d.value / max) * 100;
        return (
          <div
            key={d.label}
            style={{
              display: "flex",
              alignItems: "center",
              gap: 20,
              opacity: interpolate(barIn, [0, 0.5], [0, 1]),
            }}
          >
            <div
              style={{
                width: 300,
                textAlign: "right",
                fontSize: TEXT_SIZES.label,
                fontWeight: 500,
                color: COLORS.text.primary,
                whiteSpace: "nowrap",
                overflow: "hidden",
                textOverflow: "ellipsis",
              }}
            >
              {d.label}
            </div>
            <div
              style={{
                flex: 1,
                height: barHeight,
                background: COLORS.panel.fill,
                border: `1px solid ${COLORS.panel.border}`,
                borderRadius: 12,
                overflow: "hidden",
                position: "relative",
              }}
            >
              <div
                style={{
                  position: "absolute",
                  right: 0,
                  top: 0,
                  height: "100%",
                  width: `${widthPct * barIn}%`,
                  background: accent,
                  borderRadius: 12,
                }}
              />
              {showValues ? (
                <div
                  style={{
                    position: "absolute",
                    right: `${Math.min(widthPct * barIn + 1.5, 72)}%`,
                    top: "50%",
                    transform: "translate(50%, -50%)",
                    fontSize: TEXT_SIZES.caption,
                    fontWeight: 700,
                    color: COLORS.text.primary,
                    fontFamily: FONTS.body,
                    whiteSpace: "nowrap",
                  }}
                >
                  {d.value}
                  {d.unit ? ` ${d.unit}` : ""}
                </div>
              ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
};
