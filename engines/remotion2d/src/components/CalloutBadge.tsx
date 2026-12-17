import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, FONTS, PANEL, RADIUS, SPRING, stateColor} from "../theme";

/**
 * CalloutBadge — رقاقة تنبيه (أيقونة + نص) تنبض بارتداد خفيف.
 * للنغمات: info (سماوي) / success (أخضر) / warning (كهرماني) / danger (مرجاني).
 */
export const CalloutBadge: React.FC<{
  text: string;
  icon?: string;
  tone?: "info" | "success" | "warning" | "danger";
  delay?: number;
  size?: "s" | "m";
}> = ({ text, icon, tone = "info", delay = 0, size = "m" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const color = stateColor(tone);

  const pop = spring({
    frame: frame - delay,
    fps,
    config: { ...SPRING, stiffness: 240, mass: 0.5 },
  });
  const scale = Math.max(pop, 0.001);

  return (
    <div
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: 14,
        direction: "rtl",
        padding: size === "s" ? "8px 18px" : "14px 26px",
        background: PANEL.background,
        border: `1.5px solid ${color}55`,
        borderRadius: RADIUS.pill,
        transform: `scale(${scale})`,
        opacity: Math.min(1, pop * 1.5),
      }}
    >
      {icon ? <Icon name={icon} size={size === "s" ? 26 : 34} color={color} static /> : null}
      <span
        style={{
          fontFamily: FONTS.body,
          fontWeight: 700,
          fontSize: size === "s" ? 24 : 30,
          color: COLORS.text.primary,
        }}
      >
        {text}
      </span>
      <span
        style={{
          width: 9,
          height: 9,
          borderRadius: "50%",
          backgroundColor: color,
        }}
      />
    </div>
  );
};
