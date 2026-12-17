import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SPRING, STAGGER, TEXT_SIZES, domainColor} from "../theme";

/**
 * SummaryMap — خريطة ملخص ذهنية: عقدة مركزية + حتى 6 فروع موصولة بخطوط
 * تُرسم تباعاً. التخطيط: عمودان جانبيان (3 يمين + 3 يسار) حول المركز.
 */
export const SummaryMap: React.FC<{
  center: string;
  centerIcon?: string;
  branches: { icon?: string; label: string; term?: string }[];
  domain?: string;
  delay?: number;
}> = ({ center, centerIcon, branches, domain, delay = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);

  const centerIn = spring({ frame: frame - delay, fps, config: SPRING });

  // مواقع الفروع: عمود يمين ثم عمود يسار، ثلاثة صفوف لكل عمود
  const positions = branches.slice(0, 6).map((_, i) => {
    const col = i % 2 === 0 ? 1 : -1; // 1 يمين، -1 يسار
    const row = Math.floor(i / 2); // 0..2
    return {
      x: col === 1 ? 78 : 22, // % مركز البطاقة
      y: [22, 50, 78][row] ?? 50, // % مركز البطاقة
      col,
    };
  });

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: "rtl" }}>
      {/* خطوط الوصل */}
      <svg
        width="100%"
        height="100%"
        viewBox="0 0 1920 1080"
        style={{ position: "absolute", inset: 0 }}
        preserveAspectRatio="none"
      >
        {positions.map((p, i) => {
          const draw = interpolate(
            frame - delay - DUR.short - i * STAGGER,
            [0, DUR.medium],
            [0, 1],
            { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
          );
          const cx = 960;
          const cy = 540;
          const bx = (p.x / 100) * 1920;
          const by = (p.y / 100) * 1080;
          return (
            <line
              key={i}
              x1={cx}
              y1={cy}
              x2={bx}
              y2={by}
              stroke={accent}
              strokeWidth={2.5}
              strokeDasharray="1"
              pathLength={1}
              strokeDashoffset={1 - draw}
              opacity={0.65}
              strokeLinecap="round"
            />
          );
        })}
      </svg>

      {/* العقدة المركزية */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "50%",
          transform: `translate(-50%, -50%) scale(${Math.max(centerIn, 0.001)})`,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 12,
          padding: "26px 46px",
          background: PANEL.background,
          border: `2px solid ${accent}`,
          borderRadius: RADIUS.l,
        }}
      >
        {centerIcon ? <Icon name={centerIcon} size={64} color={accent} delay={delay + DUR.micro} /> : null}
        <div
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 800,
            fontSize: TEXT_SIZES.subtitle - 4,
            color: COLORS.text.primary,
            textAlign: "center",
          }}
        >
          {center}
        </div>
      </div>

      {/* الفروع */}
      {branches.slice(0, 6).map((b, i) => {
        const p = positions[i];
        const bIn = spring({
          frame: frame - delay - DUR.short - i * STAGGER,
          fps,
          config: { ...SPRING, stiffness: 220, mass: 0.6 },
        });
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: `${p.x}%`,
              top: `${p.y}%`,
              transform: `translate(-50%, -50%) scale(${Math.max(bIn, 0.001)})`,
              display: "flex",
              alignItems: "center",
              gap: 14,
              direction: p.col === 1 ? "rtl" : "ltr",
              padding: "16px 24px",
              background: PANEL.background,
              border: PANEL.border,
              borderRadius: RADIUS.m,
              minWidth: 280,
            }}
          >
            {b.icon ? <Icon name={b.icon} size={40} color={accent} static /> : null}
            <div style={{ display: "flex", flexDirection: "column", lineHeight: 1.25 }}>
              <span
                style={{
                  fontFamily: FONTS.body,
                  fontWeight: 700,
                  fontSize: TEXT_SIZES.caption,
                  color: COLORS.text.primary,
                }}
              >
                {b.label}
              </span>
              {b.term ? (
                <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted, direction: "ltr" }}>
                  {b.term}
                </span>
              ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
};
