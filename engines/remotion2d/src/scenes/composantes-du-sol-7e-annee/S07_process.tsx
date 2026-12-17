import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";
import { LeaderLabel } from "../../components/LeaderLabel";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

const prog = (frame: number, a: number, b: number) =>
  interpolate(frame, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASING });

/** S07 — الكشف عن الدبال بالحرق (F06): دخان أسود فوق النار. */
export const S07Process: React.FC = () => {
  const frame = useCurrentFrame();
  const heat = prog(frame, 60, 300);
  const smoke = Array.from({ length: 7 }, (_, i) => {
    const cycle = 150;
    const t = ((frame * 1 + i * 37) % cycle) / cycle;
    return { x: 420 + (i % 3) * 36 + Math.sin(i * 7) * 10, y: 105 - t * 130, r: 14 + t * 26, o: (1 - t) * 0.85, t };
  });
  return (
    <LabShell chapter="الكشف المخبري عن المكوّنات" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الكشف عن الدّبال: الحرق فوق النّار
        </div>
        <div style={{ position: "relative", width: 900, height: 560, marginTop: 10, opacity: fadeIn(frame, 20) }}>
          <svg width={900} height={560} viewBox="0 0 900 560" style={{ overflow: "visible" }}>
            {frame > 240 && smoke.map((s, i) => (
              <circle key={i} cx={s.x} cy={s.y} r={s.r} fill={C.ink} opacity={s.o * prog(frame, 240, 330)} />
            ))}
            <path d="M450,472 Q408,398 432,332 Q438,314 450,298 Q462,314 468,332 Q492,398 450,472 Z" fill={C.state.warning} opacity={0.35 + 0.55 * heat} stroke={C.ink} strokeWidth={2.5} strokeLinejoin="round" />
            <line x1={360} y1={478} x2={540} y2={478} stroke={C.ink} strokeWidth={5} strokeLinecap="round" />
            <path d="M300,270 L300,110 Q450,84 600,110 L600,270 Q600,300 570,300 L330,300 Q300,300 300,270" fill={C.glass} opacity={0.35} stroke={C.ink} strokeWidth={3.5} />
            <path d="M316,262 L316,196 Q450,176 584,196 L584,262 Q450,282 316,262" fill={C.ink} opacity={0.25 + 0.75 * heat} />
          </svg>
          <LeaderLabel x={36} y={44} text="أنبوب فوق النّار" side="left" length={140} delay={90} size={38} />
          <LeaderLabel x={72} y={30} text="دخان أسود" term="دليل الدّبال" side="right" length={150} delay={330} size={38} active={frame >= 330} />
          <LeaderLabel x={68} y={66} text="تربة مسودّة" side="right" length={150} delay={430} size={38} active={frame >= 430} />
        </div>
        <div style={{ fontFamily: F.body, fontSize: 34, color: C.support, textAlign: "center", opacity: fadeIn(frame, 520) }}>
          تجربة تُنجز دائمًا بإشراف الأستاذ في المختبر
        </div>
      </div>
    </LabShell>
  );
};

export const S07_PROCESS_META = {
  id: "composantes-du-sol-s07-process",
  durationInFrames: 765,
  component: S07Process as unknown as React.FC<Record<string, unknown>>,
  description: "الكشف عن الدبال بالحرق — process (25.5 ث)",
};
