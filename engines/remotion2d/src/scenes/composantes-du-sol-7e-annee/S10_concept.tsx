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

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

/** S10 — الهواء في التربة (F10): منافذ الدخول وجيوب الهواء الداخلية. */
export const S10Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const flow = (delay: number) =>
    interpolate(frame - delay, [0, 140], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASING });
  return (
    <LabShell chapter="مكوّنات التّربة ومصادرها" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الهواء ينفذ إلى التّربة
        </div>
        <div style={{ position: "relative", width: 1220, height: 560, marginTop: 16, opacity: fadeIn(frame, 24) }}>
          <svg width={1220} height={560} viewBox="0 0 1220 560" style={{ overflow: "visible" }}>
            <rect x={20} y={110} width={1180} height={410} rx={18} fill={C.state.warning} opacity={0.3} stroke={C.ink} strokeWidth={3} />
            <line x1={20} y1={110} x2={1200} y2={110} stroke={C.state.success} strokeWidth={8} strokeLinecap="round" />
            <path d="M240,110 q60,120 0,210 q-50,80 10,150" fill="none" stroke={C.ink} strokeWidth={14} strokeLinecap="round" opacity={0.55} />
            <path d="M640,110 q-40,140 30,230 q60,80 20,140" fill="none" stroke={C.ink} strokeWidth={14} strokeLinecap="round" opacity={0.55} />
            <circle cx={980} cy={180} r={34} fill={C.surface.sunken} stroke={C.ink} strokeWidth={3} />
            <path d="M980,180 q150,40 160,140 q6,80 -60,130" fill="none" stroke={C.ink} strokeWidth={12} strokeLinecap="round" opacity={0.5} />
            {[
              { x: 240, d: 60 },
              { x: 640, d: 220 },
              { x: 980, d: 380 },
            ].map((a, i) => (
              <g key={i} opacity={0.35 + 0.65 * flow(a.d)}>
                <line x1={a.x} y1={30} x2={a.x} y2={84} stroke={C.glass} strokeWidth={10} strokeLinecap="round" />
                <path d={`M${a.x - 22},70 L${a.x},98 L${a.x + 22},70`} fill="none" stroke={C.glass} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
              </g>
            ))}
            <ellipse cx={340} cy={430} rx={74} ry={26} fill={C.surface.raised} stroke={C.ink} strokeWidth={2.5} opacity={fadeIn(frame, 520)} />
            <ellipse cx={760} cy={470} rx={62} ry={22} fill={C.surface.raised} stroke={C.ink} strokeWidth={2.5} opacity={fadeIn(frame, 580)} />
            <ellipse cx={1040} cy={400} rx={54} ry={20} fill={C.surface.raised} stroke={C.ink} strokeWidth={2.5} opacity={fadeIn(frame, 640)} />
          </svg>
          <LeaderLabel x={8} y={22} text="الحرث" side="left" length={130} delay={60} size={38} active={inRange(frame, 60, 220)} />
          <LeaderLabel x={48} y={14} text="ثقوب وحفر" side="right" length={130} delay={220} size={38} active={inRange(frame, 220, 380)} />
          <LeaderLabel x={80} y={40} text="جحور الحيوانات" side="right" length={140} delay={380} size={38} active={inRange(frame, 380, 540)} />
          <LeaderLabel x={30} y={80} text="هواء داخل المسام" side="left" length={150} delay={540} size={38} active={inRange(frame, 540, 750)} />
        </div>
      </div>
    </LabShell>
  );
};

export const S10_CONCEPT_META = {
  id: "composantes-du-sol-s10-concept",
  durationInFrames: 750,
  component: S10Concept as unknown as React.FC<Record<string, unknown>>,
  description: "الهواء داخل التربة — concept (25.0 ث)",
};
