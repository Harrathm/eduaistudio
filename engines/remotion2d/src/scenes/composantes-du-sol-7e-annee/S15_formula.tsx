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

const Cylinder: React.FC<{ label: string; fillFraction: number; delay: number; accent?: boolean }> = ({ label, fillFraction, delay, accent }) => {
  const frame = useCurrentFrame();
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14, opacity: fadeIn(frame, delay) }}>
      <svg width={220} height={340} viewBox="0 0 220 340" style={{ overflow: "visible" }}>
        <rect x={35} y={20} width={150} height={300} rx={14} fill={C.surface.raised} stroke={accent ? C.accent : C.ink} strokeWidth={accent ? 4 : 3} />
        <rect x={47} y={320 - 280 * fillFraction} width={126} height={280 * fillFraction} fill={accent ? C.accentScale.a30 : C.glass} stroke={C.ink} strokeWidth={1.5} />
        {[0, 1, 2, 3, 4].map((i) => (
          <line key={i} x1={140} y1={70 + i * 55} x2={185} y2={70 + i * 55} stroke={C.support} strokeWidth={2.5} strokeLinecap="round" />
        ))}
      </svg>
      <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 36, color: accent ? C.accent : C.ink, textAlign: "center" }}>{label}</div>
    </div>
  );
};

/** S15 — الاستباقية (F15): الفرق بين المسكوب والنافذ هو الماء المحتبس. */
export const S15Formula: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter="أنواع التّربة والنّفاذيّة والاستباقيّة" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          قياس الاستباقيّة
        </div>
        <div style={{ display: "flex", flexDirection: "row", alignItems: "flex-start", gap: 54, marginTop: 22 }}>
          <Cylinder label="الماء المسكوب" fillFraction={0.92} delay={40} />
          <div style={{ fontSize: 64, fontWeight: 700, color: C.ink, marginTop: 130, opacity: fadeIn(frame, 300) }}>−</div>
          <Cylinder label="الماء النّافذ" fillFraction={0.55} delay={180} />
        </div>
        <div style={{ display: "flex", flexDirection: "row", alignItems: "center", gap: 22, marginTop: 18 }}>
          <Chip text="الاستباقيّة" delay={380} />
          <div style={{ fontSize: 54, color: C.ink, fontWeight: 700, opacity: fadeIn(frame, 450) }}>=</div>
          <Chip text="حجم الماء المسكوب" delay={470} />
          <div style={{ fontSize: 54, color: C.ink, fontWeight: 700, opacity: fadeIn(frame, 540) }}>−</div>
          <Chip text="حجم الماء النّافذ" delay={560} accent />
        </div>
        <div style={{ fontFamily: F.body, fontSize: 36, color: C.text.secondary, textAlign: "center", marginTop: 16, opacity: fadeIn(frame, 630) }}>
          الفرق هو الماء المحتبس فعليًّا داخل التّربة
        </div>
      </div>
    </LabShell>
  );
};

export const S15_FORMULA_META = {
  id: "composantes-du-sol-s15-formula",
  durationInFrames: 720,
  component: S15Formula as unknown as React.FC<Record<string, unknown>>,
  description: "قياس الاستباقية — formula (24.0 ث)",
};
