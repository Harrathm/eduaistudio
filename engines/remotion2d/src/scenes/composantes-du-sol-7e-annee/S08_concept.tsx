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

/** S08 — الماء والأملاح المعدنية الذائبة (F07): مصدران ومسام مملوءة. */
export const S08Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const grains = Array.from({ length: 8 }, (_, i) => ({ x: 90 + (i % 4) * 210, y: 175 + Math.floor(i / 4) * 165, r: 52 + ((i * 11) % 20) }));
  const salts = Array.from({ length: 14 }, (_, i) => ({ x: 180 + ((i * 57 + 19) % 620), y: 210 + ((i * 31 + 7) % 170), r: 5 + ((i * 3) % 5) }));
  return (
    <LabShell chapter="مكوّنات التّربة ومصادرها" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          ماء وأملاح معدنيّة ذائبة
        </div>
        <div style={{ position: "relative", width: 1180, height: 560, marginTop: 16, opacity: fadeIn(frame, 24) }}>
          <svg width={1180} height={560} viewBox="0 0 1180 560" style={{ overflow: "visible" }}>
            <rect x={20} y={80} width={1140} height={440} rx={18} fill={C.surface.sunken} stroke={C.ink} strokeWidth={3} />
            {grains.map((g, i) => (
              <circle key={i} cx={g.x} cy={g.y} r={g.r} fill={C.state.warning} opacity={0.55} stroke={C.ink} strokeWidth={2.5} />
            ))}
            <ellipse cx={420} cy={330} rx={150} ry={58} fill={C.glass} opacity={0.75} stroke={C.ink} strokeWidth={2} />
            <ellipse cx={820} cy={380} rx={130} ry={50} fill={C.glass} opacity={0.75} stroke={C.ink} strokeWidth={2} />
            {salts.map((s, i) => (
              <circle key={`salt${i}`} cx={s.x} cy={s.y} r={s.r} fill={C.surface.raised} stroke={C.ink} strokeWidth={1.5} opacity={fadeIn(frame, 300 + i * 14)} />
            ))}
            <path d="M980,520 L700,410" stroke={inRange(frame, 120, 300) ? C.accent : C.support} strokeWidth={5} strokeLinecap="round" fill="none" />
            <path d="M200,520 L380,400" stroke={inRange(frame, 330, 520) ? C.accent : C.support} strokeWidth={5} strokeLinecap="round" fill="none" />
          </svg>
          <LeaderLabel x={78} y={30} text="تحلّل الصّخرة الأمّ" side="right" length={150} delay={120} size={38} active={inRange(frame, 120, 300)} />
          <LeaderLabel x={30} y={62} text="تفكيك الموادّ العضويّة" side="left" length={120} delay={330} size={38} active={inRange(frame, 330, 540)} />
          <LeaderLabel x={58} y={84} text="أملاح ذائبة في الماء" term="Les sels minéraux dissous" side="right" length={160} delay={550} size={38} active={inRange(frame, 550, 735)} />
        </div>
        <div style={{ fontFamily: F.body, fontSize: 36, color: C.text.secondary, textAlign: "center", opacity: fadeIn(frame, 560) }}>
          ماء المسام يحمل الأملاح الذائبة بين الحبيبات
        </div>
      </div>
    </LabShell>
  );
};

export const S08_CONCEPT_META = {
  id: "composantes-du-sol-s08-concept",
  durationInFrames: 735,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "الماء والأملاح المعدنية الذائبة — concept (24.5 ث)",
};
