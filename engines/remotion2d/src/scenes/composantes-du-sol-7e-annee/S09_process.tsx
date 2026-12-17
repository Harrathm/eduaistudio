import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";
import { LeaderLabel } from "../../components/LeaderLabel";
import { IndicatorVial } from "../../components/IndicatorVial";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

/** S09 — الكشف عن الماء (بخار F08) والأملاح (فوران بحمض كلور الماء F09). */
export const S09Process: React.FC = () => {
  const frame = useCurrentFrame();
  const bubbles = Array.from({ length: 9 }, (_, i) => {
    const cycle = 110;
    const t = ((frame + i * 23) % cycle) / cycle;
    return { x: 90 + ((i * 37) % 130), y: 215 - t * 120, r: 5 + t * 10, o: (1 - t) * 0.9 };
  });
  return (
    <LabShell chapter="الكشف المخبري عن المكوّنات" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الكشف عن الماء والأملاح المعدنيّة
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 90, marginTop: 18 }}>
          <div style={{ position: "relative", width: 640, height: 520, opacity: fadeIn(frame, 20) }}>
            <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 44, color: C.ink, textAlign: "center" }}>الماء: تسخين التّربة في أنبوب</div>
            <svg width={640} height={400} viewBox="0 0 640 400" style={{ marginTop: 10, overflow: "visible" }}>
              {[0, 1, 2].map((i) => (
                <path
                  key={i}
                  d={`M${378 + i * 46},178 q-24,-44 0,-86 q24,-42 0,-84`}
                  fill="none"
                  stroke={C.support}
                  strokeWidth={6}
                  strokeLinecap="round"
                  strokeDasharray={260}
                  strokeDashoffset={260 * (1 - interpolate(frame, [120 + i * 40, 320 + i * 40], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: EASING }))}
                />
              ))}
              <path d="M350,190 L350,330 Q350,360 380,360 L470,360 Q500,360 500,330 L500,190" fill={C.glass} opacity={0.4} stroke={C.ink} strokeWidth={3.5} />
              <path d="M356,302 L356,330 Q356,352 378,352 L472,352 Q494,352 494,330 L494,302 Q425,318 356,302" fill={C.state.warning} opacity={0.75} stroke={C.ink} strokeWidth={2.5} strokeLinejoin="round" />
            </svg>
            <LeaderLabel x={30} y={125} text="بخار الماء" term="دليل وجود الماء" side="right" length={100} delay={340} size={36} active={inRange(frame, 340, 520)} />
          </div>

          <div style={{ position: "relative", width: 640, height: 520, opacity: fadeIn(frame, 470) }}>
            <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 44, color: C.ink, textAlign: "center" }}>الأملاح: قطرات حمض كلور الماء</div>
            <div style={{ position: "absolute", left: 150, top: 56 }}>
              <IndicatorVial width={300} delay={480} fill={0.5} flipAt={99999} showDrop={false} caption="" />
              {frame >= 590 &&
                bubbles.map((b, i) => (
                  <div
                    key={i}
                    style={{
                      position: "absolute",
                      left: b.x,
                      top: b.y,
                      width: b.r * 2,
                      height: b.r * 2,
                      borderRadius: "50%",
                      border: `2px solid ${C.ink}`,
                      backgroundColor: C.surface.raised,
                      opacity: b.o,
                    }}
                  />
                ))}
            </div>
            <LeaderLabel x={76} y={58} text="فوران واضح" term="دليل الأملاح المعدنيّة" side="right" length={120} delay={640} size={36} active={inRange(frame, 640, 825)} />
          </div>
        </div>
      </div>
    </LabShell>
  );
};

export const S09_PROCESS_META = {
  id: "composantes-du-sol-s09-process",
  durationInFrames: 825,
  component: S09Process as unknown as React.FC<Record<string, unknown>>,
  description: "الكشف عن الماء والأملاح — process (27.5 ث)",
};
