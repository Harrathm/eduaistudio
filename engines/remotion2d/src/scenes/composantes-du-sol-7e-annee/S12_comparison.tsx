import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

const Beaker: React.FC<{ delay: number; active: boolean; fill: string; grain: "leaf" | "pale" | "big" | "smooth"; name: string }> = ({ delay, active, fill, grain, name }) => {
  const frame = useCurrentFrame();
  const dots = Array.from({ length: grain === "big" ? 7 : 14 }, (_, i) => ({ x: 64 + ((i * 47 + 11) % 180), y: 96 + ((i * 31 + 5) % 130), r: grain === "big" ? 15 + ((i * 5) % 12) : grain === "smooth" ? 6 : 8 }));
  return (
    <div style={{ width: 330, display: "flex", flexDirection: "column", alignItems: "center", opacity: fadeIn(frame, delay) }}>
      <svg width={330} height={340} viewBox="0 0 330 340" style={{ overflow: "visible" }}>
        <path d="M70,50 L260,50 L290,300 Q292,322 270,322 L60,322 Q38,322 40,300 Z" fill={C.surface.raised} stroke={active ? C.accent : C.ink} strokeWidth={active ? 4 : 3} strokeLinejoin="round" />
        <path d="M78,120 L252,120 L272,300 Q273,310 262,310 L68,310 Q57,310 58,300 Z" fill={fill} />
        {dots.map((d, i) => (
          <circle key={i} cx={d.x} cy={d.y} r={d.r} fill={grain === "pale" ? C.support : C.surface.raised} opacity={grain === "smooth" ? 0.35 : 0.8} stroke={C.ink} strokeWidth={1.2} />
        ))}
        {grain === "leaf" &&
          [0, 1, 2].map((i) => (
            <path key={i} d="M0,-18 Q16,0 0,20 Q-16,0 0,-18" transform={`translate(${120 + i * 55} ${180 + (i % 2) * 40}) rotate(${i * 40 - 30})`} fill={C.state.success} stroke={C.ink} strokeWidth={1.5} />
          ))}
      </svg>
      <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 40, color: active ? C.accent : C.ink, textAlign: "center", marginTop: 6 }}>{name}</div>
    </div>
  );
};

/** S12 — أنواع التربة الأربعة (F12): مقارنة بأربعة أكواب مخبرية. */
export const S12Comparison: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter="أنواع التّربة والنّفاذيّة والاستباقيّة" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          أربعة أنواع من التّربة
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 44, marginTop: 22 }}>
          <Beaker delay={40} active={inRange(frame, 40, 200)} fill={C.ink} grain="leaf" name="الدّبّاليّة" />
          <Beaker delay={180} active={inRange(frame, 180, 330)} fill={C.surface.band} grain="pale" name="الكلسيّة" />
          <Beaker delay={320} active={inRange(frame, 320, 470)} fill={C.state.warning} grain="big" name="الرّمليّة" />
          <Beaker delay={460} active={inRange(frame, 460, 660)} fill={C.state.warning} grain="smooth" name="الطّينيّة" />
        </div>
        <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 38, color: C.text.secondary, textAlign: "center", opacity: fadeIn(frame, 560) }}>
          الاختلاف في النّسب والأحجام وكيفيّة التّراصّ
        </div>
      </div>
    </LabShell>
  );
};

export const S12_COMPARISON_META = {
  id: "composantes-du-sol-s12-comparison",
  durationInFrames: 660,
  component: S12Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "أنواع التربة الأربعة — comparison (22.0 ث)",
};
