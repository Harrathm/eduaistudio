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

/** S01 — افتتاحية: حفنة تراب واحدة؟ (hook من F01) — بناء يدوي احتياطي (حصّة الوكلاء الفرعيين نافذة). */
export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const moundIn = fadeIn(frame, 12);
  const grains = Array.from({ length: 26 }, (_, i) => ({
    x: 60 + ((i * 47 + 13) % 280),
    y: 96 + ((i * 29 + 7) % 64),
    r: 3 + ((i * 7) % 5),
    dark: i % 3 === 0,
  }));
  return (
    <LabShell chapter={null} dir="rtl" quiet>
      <div style={{ position: "relative", width: "100%", display: "flex", flexDirection: "column", alignItems: "center", backgroundColor: "transparent" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 76, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          مكوّنات التّربة وخصائصها
        </div>
        <div style={{ fontFamily: F.body, fontWeight: 400, fontSize: 40, color: C.text.secondary, textAlign: "center", marginTop: 18, opacity: fadeIn(frame, 18) }}>
          حفنة تراب… مزيج من عناصر متعدّدة
        </div>

        <div style={{ position: "relative", width: 900, height: 330, marginTop: 30 }}>
          <svg width={400} height={190} viewBox="0 0 400 190" style={{ position: "absolute", left: 250, top: 110, opacity: moundIn, overflow: "visible" }}>
            <path d="M30,175 Q200,25 370,175 Z" fill={C.state.warning} stroke={C.ink} strokeWidth={3} strokeLinejoin="round" />
            {grains.map((g, i) => (
              <circle key={i} cx={g.x} cy={g.y} r={g.r} fill={g.dark ? C.ink : C.surface.raised} />
            ))}
          </svg>
          <LeaderLabel x={30} y={52} text="موادّ معدنيّة؟" side="left" length={150} delay={70} size={40} />
          <LeaderLabel x={72} y={38} text="موادّ عضويّة؟" side="right" length={150} delay={110} size={40} />
          <LeaderLabel x={28} y={78} text="ماء وأملاح؟" side="left" length={150} delay={150} size={40} />
          <LeaderLabel x={74} y={82} text="هواء؟" side="right" length={150} delay={190} size={40} />
        </div>

        <div style={{ fontFamily: F.body, fontSize: 32, color: C.support, textAlign: "center", opacity: fadeIn(frame, 220) }}>
          السّنة السّابعة أساسي — علوم الحياة والأرض
        </div>
      </div>
    </LabShell>
  );
};

export const S01_INTRO_META = {
  id: "composantes-du-sol-s01-intro",
  durationInFrames: 330,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "افتتاحية: حفنة تراب واحدة؟ — intro (11.0 ث)",
};
