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

const ArrowLeft: React.FC<{ active: boolean }> = ({ active }) => (
  <svg width={120} height={48} viewBox="0 0 120 48" style={{ flexShrink: 0 }}>
    <line x1={112} y1={24} x2={30} y2={24} stroke={active ? C.accent : C.support} strokeWidth={5} strokeLinecap="round" />
    <path d="M38,8 L14,24 L38,40" fill="none" stroke={active ? C.accent : C.support} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" />
  </svg>
);

const Station: React.FC<{ title: string; sub: string; delay: number; active: boolean; children: React.ReactNode }> = ({ title, sub, delay, active, children }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        width: 460,
        height: 470,
        backgroundColor: C.surface.raised,
        border: `3px solid ${active ? C.accent : C.ink}`,
        borderRadius: SCIENCE_LAB.radius.l,
        padding: 30,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        opacity: fadeIn(frame, delay),
      }}
    >
      <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 42, color: active ? C.accent : C.ink, textAlign: "center", lineHeight: 1.3 }}>{title}</div>
      <div style={{ fontFamily: F.body, fontSize: 30, color: C.support, textAlign: "center", marginTop: 8 }}>{sub}</div>
      {children}
    </div>
  );
};

/** S06 — المواد العضوية والدبال (F05): أوراق وبقايا ميتة تتفكك فتكوّن الدبال. */
export const S06Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const leaves = Array.from({ length: 6 }, (_, i) => ({ x: 60 + (i % 3) * 120, y: 70 + Math.floor(i / 3) * 110, r: (i * 37) % 70 - 35 }));
  return (
    <LabShell chapter="مكوّنات التّربة ومصادرها" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الموادّ العضويّة تكوّن الدّبال
        </div>
        <div style={{ display: "flex", flexDirection: "row", alignItems: "center", gap: 18, marginTop: 30 }}>
          <Station title="أوراق وبقايا ميّتة" sub="مصدر حيويّ" delay={30} active={inRange(frame, 30, 300)}>
            <svg width={400} height={300} viewBox="0 0 400 300" style={{ marginTop: 20, overflow: "visible" }}>
              {leaves.map((l, i) => (
                <path key={i} d="M0,-34 Q30,0 0,38 Q-30,0 0,-34" transform={`translate(${l.x} ${l.y}) rotate(${l.r})`} fill={C.state.success} opacity={0.75} stroke={C.ink} strokeWidth={2} />
              ))}
              <path d="M60,250 Q200,205 340,250" fill="none" stroke={C.ink} strokeWidth={4} strokeLinecap="round" />
            </svg>
          </Station>
          <ArrowLeft active={inRange(frame, 210, 420)} />
          <Station title="تتحوّل داخل التّربة" sub="تفكيك البقايا" delay={300} active={inRange(frame, 330, 540)}>
            <svg width={400} height={300} viewBox="0 0 400 300" style={{ marginTop: 20, overflow: "visible" }}>
              <rect x={40} y={60} width={320} height={180} rx={16} fill={C.state.warning} opacity={0.35} stroke={C.ink} strokeWidth={3} />
              {[0, 1, 2, 3].map((i) => (
                <path key={i} d="M0,-26 Q22,0 0,30 Q-22,0 0,-26" transform={`translate(${110 + i * 60} ${140}) rotate(${(i * 43) % 80 - 40})`} fill={C.state.warning} opacity={0.8} stroke={C.ink} strokeWidth={2} />
              ))}
            </svg>
          </Station>
          <ArrowLeft active={inRange(frame, 450, 650)} />
          <Station title="الدّبال (L'humus)" sub="النّاتج العضوي في التّربة" delay={540} active={inRange(frame, 540, 780)}>
            <svg width={400} height={300} viewBox="0 0 400 300" style={{ marginTop: 20, overflow: "visible" }}>
              <path d="M50,235 Q200,120 350,235 Z" fill={C.ink} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
              {[0, 1, 2, 3, 4, 5].map((i) => (
                <circle key={i} cx={110 + i * 38} cy={205 - (i % 3) * 14} r={7} fill={C.surface.raised} />
              ))}
            </svg>
          </Station>
        </div>
      </div>
    </LabShell>
  );
};

export const S06_CONCEPT_META = {
  id: "composantes-du-sol-s06-concept",
  durationInFrames: 780,
  component: S06Concept as unknown as React.FC<Record<string, unknown>>,
  description: "المواد العضوية: الدبال — concept (26.0 ث)",
};
