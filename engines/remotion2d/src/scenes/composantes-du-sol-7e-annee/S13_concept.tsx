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

const prog = (frame: number, a: number, b: number) =>
  interpolate(frame, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASING });

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

const Gauge: React.FC<{ label: string; valueLabel: string; fraction: number; delay: number; active: boolean }> = ({ label, valueLabel, fraction, delay, active }) => {
  const frame = useCurrentFrame();
  const w = prog(frame, delay, delay + 120) * fraction;
  return (
    <div style={{ width: 560, opacity: fadeIn(frame, delay - 30) }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <span style={{ fontFamily: F.body, fontWeight: 700, fontSize: 40, color: active ? C.accent : C.ink }}>{label}</span>
        <span style={{ fontFamily: F.body, fontSize: 34, color: C.support }}>{valueLabel}</span>
      </div>
      <div style={{ height: 30, border: `2.5px solid ${C.ink}`, borderRadius: 999, backgroundColor: C.surface.raised, marginTop: 10, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${w * 100}%`, backgroundColor: active ? C.accent : C.support }} />
      </div>
    </div>
  );
};

/** S13 — التربة الطينية (F13): حبيبات متراصة، نفاذية ضعيفة، استباقية عالية، صعبة الاستغلال. */
export const S13Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const plates = Array.from({ length: 30 }, (_, i) => ({
    x: 50 + ((i * 53 + 9) % 430),
    y: 60 + ((i * 37 + 5) % 240),
    r: 13 + ((i * 3) % 7),
    rot: ((i * 29) % 50) - 25,
  }));
  return (
    <LabShell chapter="أنواع التّربة والنّفاذيّة والاستباقيّة" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          التّربة الطّينيّة: حبيبات صغيرة متراصّة
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 70, marginTop: 24, alignItems: "flex-start" }}>
          <div style={{ position: "relative", width: 560, height: 400, opacity: fadeIn(frame, 30) }}>
            <svg width={560} height={360} viewBox="0 0 560 360" style={{ overflow: "visible" }}>
              <rect x={8} y={8} width={544} height={344} rx={16} fill={C.surface.sunken} stroke={C.ink} strokeWidth={3} />
              {plates.map((p, i) => (
                <ellipse key={i} cx={p.x} cy={p.y} rx={p.r * 1.7} ry={p.r * 0.62} fill={C.state.warning} opacity={0.62} stroke={C.ink} strokeWidth={1.5} transform={`rotate(${p.rot} ${p.x} ${p.y})`} />
              ))}
            </svg>
            <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 36, color: inRange(frame, 120, 340) ? C.accent : C.text.secondary, textAlign: "center", marginTop: 12, opacity: fadeIn(frame, 120) }}>
              تراصّ شديد — مسامّ ضيّقة
            </div>
          </div>

          <div style={{ display: "flex", flexDirection: "column", gap: 44, marginTop: 30 }}>
            <Gauge label="النّفاذيّة" valueLabel="ضعيفة" fraction={0.22} delay={360} active={inRange(frame, 360, 560)} />
            <Gauge label="الاستباقيّة" valueLabel="عالية" fraction={0.9} delay={580} active={inRange(frame, 580, 855)} />
          </div>
        </div>
        <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 38, color: C.ink, textAlign: "center", marginTop: 26, opacity: fadeIn(frame, 700) }}>
          لذلك هي تربة صعبة الاستغلال
        </div>
      </div>
    </LabShell>
  );
};

export const S13_CONCEPT_META = {
  id: "composantes-du-sol-s13-concept",
  durationInFrames: 855,
  component: S13Concept as unknown as React.FC<Record<string, unknown>>,
  description: "التربة الطينية: مثال مفصل — concept (28.5 ث)",
};
