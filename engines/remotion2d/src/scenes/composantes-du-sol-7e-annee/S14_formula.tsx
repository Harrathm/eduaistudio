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

const Chip: React.FC<{ text: string; delay: number; accent?: boolean }> = ({ text, delay, accent }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        backgroundColor: accent ? C.accent : C.surface.raised,
        color: accent ? C.text.onAccent : C.ink,
        border: `2.5px solid ${accent ? C.accent : C.ink}`,
        borderRadius: SCIENCE_LAB.radius.l,
        padding: "18px 34px",
        fontFamily: F.body,
        fontWeight: 700,
        fontSize: 42,
        opacity: fadeIn(frame, delay),
        whiteSpace: "nowrap",
      }}
    >
      {text}
    </div>
  );
};

/** S14 — النفاذية (F14): سكب وقياس الزمن ثم الصيغة. بدون أرقام مخترعة — رموز لفظية فقط. */
export const S14Formula: React.FC = () => {
  const frame = useCurrentFrame();
  const pour = prog(frame, 90, 300);
  const drops = Array.from({ length: 5 }, (_, i) => {
    const cycle = 90;
    const t = ((frame + i * 19) % cycle) / cycle;
    return { y: 250 + t * 130, o: (1 - t) * 0.95 };
  });
  return (
    <LabShell chapter="أنواع التّربة والنّفاذيّة والاستباقيّة" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          قياس النّفاذيّة
        </div>
        <div style={{ position: "relative", height: 440, marginTop: 6, opacity: fadeIn(frame, 20) }}>
          <svg width={760} height={440} viewBox="0 0 760 440" style={{ overflow: "visible" }}>
            <path d="M300,40 L460,40 L500,190 L260,190 Z" fill={C.glass} opacity={0.45} stroke={C.ink} strokeWidth={3.5} strokeLinejoin="round" />
            <rect x={348} y={40} width={16} height={130 * pour} fill={C.glass} stroke={C.ink} strokeWidth={1.5} />
            <path d="M300,200 L460,200 L440,330 L320,330 Z" fill={C.state.warning} opacity={0.6} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
            {frame > 300 &&
              drops.map((d, i) => (
                <ellipse key={i} cx={356} cy={d.y} rx={7} ry={11} fill={C.glass} stroke={C.ink} strokeWidth={1.5} opacity={d.o} />
              ))}
            <rect x={300} y={340} width={160} height={80} rx={10} fill={C.glass} opacity={0.5} stroke={C.ink} strokeWidth={3} />
            <rect x={312} y={392 - 44 * pour} width={136} height={44 * pour} fill={C.glass} stroke={C.ink} strokeWidth={1.5} />
          </svg>
          <div style={{ position: "absolute", top: 120, right: -30, backgroundColor: C.surface.raised, border: `2.5px solid ${C.ink}`, borderRadius: SCIENCE_LAB.radius.m, padding: "14px 26px", fontFamily: F.body, fontWeight: 700, fontSize: 36, color: C.ink, opacity: fadeIn(frame, 330) }}>
            زمن نفاذ الماء
          </div>
          <div style={{ position: "absolute", top: 120, left: -30, backgroundColor: C.surface.raised, border: `2.5px solid ${C.ink}`, borderRadius: SCIENCE_LAB.radius.m, padding: "14px 26px", fontFamily: F.body, fontWeight: 700, fontSize: 36, color: C.ink, opacity: fadeIn(frame, 60) }}>
            حجم الماء المسكوب
          </div>
        </div>

        <div style={{ display: "flex", flexDirection: "row", alignItems: "center", gap: 22, marginTop: 8 }}>
          <Chip text="النّفاذيّة" delay={430} />
          <div style={{ fontSize: 54, color: C.ink, fontWeight: 700, opacity: fadeIn(frame, 500) }}>=</div>
          <Chip text="حجم الماء المسكوب" delay={520} />
          <div style={{ fontSize: 54, color: C.ink, fontWeight: 700, opacity: fadeIn(frame, 590) }}>÷</div>
          <Chip text="زمن نفاذ الماء" delay={610} accent />
        </div>
      </div>
    </LabShell>
  );
};

export const S14_FORMULA_META = {
  id: "composantes-du-sol-s14-formula",
  durationInFrames: 750,
  component: S14Formula as unknown as React.FC<Record<string, unknown>>,
  description: "قياس النفاذية — formula (25.0 ث)",
};
