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

/** S03 — التربة مزيج من عديد العناصر (F01): مقطع عرضي بأربع مناطق وتسميات قائدة متتابعة. */
export const S03Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const sand = Array.from({ length: 12 }, (_, i) => ({ x: 40 + ((i * 53 + 9) % 420), y: 150 + ((i * 23 + 5) % 120), r: 16 + ((i * 5) % 12) }));
  const clay = Array.from({ length: 16 }, (_, i) => ({ x: 520 + ((i * 41 + 17) % 400), y: 165 + ((i * 19 + 3) % 110), r: 8 + ((i * 3) % 6) }));
  return (
    <LabShell chapter="مكوّنات التّربة ومصادرها" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 68, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          التّربة مزيج من عديد العناصر
        </div>
        <div style={{ position: "relative", width: 1080, height: 470, marginTop: 26, opacity: fadeIn(frame, 30) }}>
          <svg width={1080} height={360} viewBox="0 0 1080 360" style={{ position: "absolute", left: 0, top: 70, overflow: "visible" }}>
            <rect x={10} y={10} width={1060} height={340} rx={18} fill={C.surface.sunken} stroke={C.ink} strokeWidth={3} />
            <rect x={10} y={10} width={1060} height={86} rx={18} fill={C.ink} opacity={0.88} />
            {sand.map((g, i) => (
              <circle key={`s${i}`} cx={g.x} cy={g.y} r={g.r} fill={C.state.warning} stroke={C.ink} strokeWidth={2} />
            ))}
            {clay.map((g, i) => (
              <ellipse key={`c${i}`} cx={g.x} cy={g.y} rx={g.r * 1.6} ry={g.r * 0.7} fill={C.state.warning} opacity={0.55} stroke={C.ink} strokeWidth={1.5} transform={`rotate(${((i * 37) % 60) - 30} ${g.x} ${g.y})`} />
            ))}
            <ellipse cx={300} cy={300} rx={86} ry={30} fill={C.glass} stroke={C.ink} strokeWidth={2} />
            <ellipse cx={760} cy={312} rx={70} ry={24} fill={C.glass} stroke={C.ink} strokeWidth={2} />
            <ellipse cx={560} cy={120} rx={58} ry={20} fill={C.surface.raised} stroke={C.ink} strokeWidth={2} />
            <ellipse cx={180} cy={320} rx={46} ry={16} fill={C.surface.raised} stroke={C.ink} strokeWidth={2} />
          </svg>
          <LeaderLabel x={6} y={30} text="رمل وطين" term="مواد معدنيّة صلبة" side="left" length={140} delay={90} size={38} active={inRange(frame, 90, 320)} />
          <LeaderLabel x={52} y={14} text="دبّال" term="المواد العضويّة" side="right" length={140} delay={330} size={38} active={inRange(frame, 330, 540)} />
          <LeaderLabel x={24} y={86} text="ماء وأملاح ذائبة" term="Les sels minéraux dissous" side="left" length={150} delay={550} size={38} active={inRange(frame, 550, 740)} />
          <LeaderLabel x={70} y={70} text="هواء" term="داخل المسام" side="right" length={140} delay={750} size={38} active={inRange(frame, 750, 930)} />
        </div>
        <div style={{ fontFamily: F.body, fontSize: 36, color: C.text.secondary, textAlign: "center", opacity: fadeIn(frame, 760) }}>
          كلّ عنصر له مصدر… وله كاشف عمليّ خاصّ به
        </div>
      </div>
    </LabShell>
  );
};

export const S03_CONCEPT_META = {
  id: "composantes-du-sol-s03-concept",
  durationInFrames: 930,
  component: S03Concept as unknown as React.FC<Record<string, unknown>>,
  description: "التربة مزيج من عديد العناصر — concept (31.0 ث)",
};
