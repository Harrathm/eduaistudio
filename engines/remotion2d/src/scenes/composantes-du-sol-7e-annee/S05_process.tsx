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

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

/** S05 — الكشف عن الرمل (خدوش الصفيحتين F03) والطين (عجينة لدنة F04). */
export const S05Process: React.FC = () => {
  const frame = useCurrentFrame();
  const scratch = prog(frame, 150, 280);
  const pour = prog(frame, 470, 560);
  const dough = prog(frame, 580, 700);
  return (
    <LabShell chapter="الكشف المخبري عن المكوّنات" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الكشف عن الرّمل والطّين
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 70, marginTop: 20 }}>
          <div style={{ position: "relative", width: 700, height: 470, opacity: fadeIn(frame, 20) }}>
            <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 46, color: C.ink, textAlign: "center" }}>الرّمل: صفيحتان زجاجيّتان</div>
            <svg width={700} height={330} viewBox="0 0 700 330" style={{ marginTop: 14, overflow: "visible" }}>
              <rect x={120} y={70} width={460} height={70} rx={12} fill={C.glass} opacity={0.55} stroke={C.ink} strokeWidth={3} />
              <rect x={120} y={190} width={460} height={70} rx={12} fill={C.glass} opacity={0.55} stroke={C.ink} strokeWidth={3} />
              <ellipse cx={350} cy={165} rx={90} ry={24} fill={C.state.warning} stroke={C.ink} strokeWidth={2} />
              {[0, 1, 2, 3, 4].map((i) => (
                <line
                  key={i}
                  x1={180 + i * 80}
                  y1={105}
                  x2={230 + i * 80}
                  y2={105}
                  stroke={C.accent}
                  strokeWidth={4}
                  strokeLinecap="round"
                  strokeDasharray={60}
                  strokeDashoffset={60 * (1 - scratch)}
                />
              ))}
              {[0, 1, 2, 3].map((i) => (
                <line
                  key={`b${i}`}
                  x1={210 + i * 90}
                  y1={225}
                  x2={265 + i * 90}
                  y2={225}
                  stroke={C.accent}
                  strokeWidth={4}
                  strokeLinecap="round"
                  strokeDasharray={60}
                  strokeDashoffset={60 * (1 - scratch)}
                />
              ))}
            </svg>
            <LeaderLabel x={42} y={94} text="خدوش على الصّفيحتين" term="دليل وجود الرّمل" side="right" length={120} delay={300} size={36} active={inRange(frame, 300, 460)} />
          </div>

          <div style={{ position: "relative", width: 700, height: 470, opacity: fadeIn(frame, 430) }}>
            <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 46, color: C.ink, textAlign: "center" }}>الطّين: صبّ الماء على التّربة</div>
            <svg width={700} height={330} viewBox="0 0 700 330" style={{ marginTop: 14, overflow: "visible" }}>
              <path d="M120,90 L580,90 L540,300 L160,300 Z" fill={C.surface.raised} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
              <rect x={330} y={20} width={120} height={70} rx={10} fill={C.glass} stroke={C.ink} strokeWidth={3} />
              <rect x={382} y={90} width={16} height={140 * pour} fill={C.glass} opacity={0.9} />
              <ellipse cx={350} cy={248} rx={60 + 120 * dough} ry={26 + 34 * dough} fill={C.state.warning} opacity={0.65} stroke={C.ink} strokeWidth={2.5} />
            </svg>
            <LeaderLabel x={18} y={112} text="عجينة لدنة" term="دليل وجود الطّين" side="right" length={110} delay={720} size={36} active={inRange(frame, 720, 810)} />
          </div>
        </div>
      </div>
    </LabShell>
  );
};

export const S05_PROCESS_META = {
  id: "composantes-du-sol-s05-process",
  durationInFrames: 810,
  component: S05Process as unknown as React.FC<Record<string, unknown>>,
  description: "الكشف عن الرمل والطين — process (27.0 ث)",
};
