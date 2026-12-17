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

/** S04 — المواد المعدنية الصلبة: الرمل والطين (F02) — مقارنة حجم الحبيبات. */
export const S04Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const sand = Array.from({ length: 9 }, (_, i) => ({ x: 40 + ((i * 61 + 11) % 360), y: 60 + ((i * 37 + 9) % 200), r: 30 + ((i * 9) % 22) }));
  const clay = Array.from({ length: 22 }, (_, i) => ({ x: 30 + ((i * 43 + 7) % 380), y: 50 + ((i * 29 + 13) % 220), r: 10 + ((i * 4) % 8) }));
  const panel = (title: string, term: string, activeDelay: number, children: React.ReactNode) => (
    <div style={{ position: "relative", width: 640, height: 430 }}>
      <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 54, color: C.ink, textAlign: "center", opacity: fadeIn(frame, activeDelay) }}>{title}</div>
      <div style={{ fontFamily: F.body, fontSize: 32, color: C.support, textAlign: "center", marginTop: 4, opacity: fadeIn(frame, activeDelay + 12) }}>{term}</div>
      {children}
    </div>
  );
  return (
    <LabShell chapter="مكوّنات التّربة ومصادرها" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          موادّ معدنيّة صلبة من تفتيت الصّخرة الأمّ
        </div>
        <div style={{ width: 1500, fontFamily: F.body, fontWeight: 700, fontSize: 36, color: inRange(frame, 560, 705) ? C.accent : C.text.secondary, textAlign: "center", marginTop: 14, opacity: fadeIn(frame, 560) }}>
          كلاهما معدنيّ صلب — يختلفان في حجم الحبيبات والسّلوك مع الماء
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 80, marginTop: 12 }}>
          {panel(
            "الرّمل",
            "Le sable — حبيبات كبيرة خشنة",
            60,
            <svg width={640} height={330} viewBox="0 0 640 330" style={{ marginTop: 10, opacity: fadeIn(frame, 60), overflow: "visible" }}>
              <rect x={6} y={6} width={628} height={318} rx={16} fill={C.surface.raised} stroke={C.ink} strokeWidth={3} />
              {sand.map((g, i) => (
                <circle key={i} cx={g.x} cy={g.y} r={g.r} fill={C.state.warning} stroke={C.ink} strokeWidth={2.5} />
              ))}
            </svg>,
          )}
          {panel(
            "الطّين",
            "L'argile — حبيبات صفيحيّة دقيقة",
            300,
            <svg width={640} height={330} viewBox="0 0 640 330" style={{ marginTop: 10, opacity: fadeIn(frame, 300), overflow: "visible" }}>
              <rect x={6} y={6} width={628} height={318} rx={16} fill={C.surface.raised} stroke={C.ink} strokeWidth={3} />
              {clay.map((g, i) => (
                <ellipse key={i} cx={g.x} cy={g.y} rx={g.r * 1.8} ry={g.r * 0.65} fill={C.state.warning} opacity={0.6} stroke={C.ink} strokeWidth={1.5} transform={`rotate(${((i * 41) % 70) - 35} ${g.x} ${g.y})`} />
              ))}
            </svg>,
          )}
        </div>
      </div>
    </LabShell>
  );
};

export const S04_CONCEPT_META = {
  id: "composantes-du-sol-s04-concept",
  durationInFrames: 705,
  component: S04Concept as unknown as React.FC<Record<string, unknown>>,
  description: "المواد المعدنية الصلبة: الرمل والطين — concept (23.5 ث)",
};
