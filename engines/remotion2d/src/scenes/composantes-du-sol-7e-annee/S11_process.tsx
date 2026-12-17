import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";
import { LeaderLabel } from "../../components/LeaderLabel";
import { SpeedBadge } from "../../components/SpeedBadge";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

/** S11 — الكشف عن الهواء (F11): فقاعات من طوبة تربة في دورق ماء، زمن حقيقي ×1. */
export const S11Process: React.FC = () => {
  const frame = useCurrentFrame();
  const bubbles = Array.from({ length: 11 }, (_, i) => {
    const cycle = 130;
    const t = ((frame + i * 29) % cycle) / cycle;
    return { x: 300 + ((i * 41) % 200), y: 420 - t * 240, r: 6 + t * 13, o: (1 - t) * 0.95 };
  });
  return (
    <LabShell chapter="الكشف المخبري عن المكوّنات" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 64, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          الكشف عن الهواء: فقاعات في الماء
        </div>
        <div style={{ position: "relative", width: 980, height: 600, marginTop: 8, opacity: fadeIn(frame, 20) }}>
          <svg width={980} height={600} viewBox="0 0 980 600" style={{ overflow: "visible" }}>
            <path d="M360,60 L620,60 L730,520 Q735,555 700,555 L280,555 Q245,555 250,520 Z" fill={C.glass} opacity={0.42} stroke={C.ink} strokeWidth={3.5} strokeLinejoin="round" />
            <line x1={315} y1={170} x2={665} y2={170} stroke={C.glass} strokeWidth={5} strokeLinecap="round" opacity={0.9} />
            <rect x={355} y={388} width={270} height={130} rx={18} fill={C.state.warning} opacity={0.75} stroke={C.ink} strokeWidth={3} />
            {[0, 1, 2, 3, 4, 5].map((i) => (
              <circle key={i} cx={400 + i * 38} cy={430 + (i % 2) * 42} r={12} fill={C.surface.sunken} stroke={C.ink} strokeWidth={1.5} />
            ))}
            {frame > 200 &&
              bubbles.map((b, i) => (
                <circle key={i} cx={b.x} cy={b.y} r={b.r} fill={C.surface.raised} stroke={C.ink} strokeWidth={2} opacity={b.o} />
              ))}
          </svg>
          <LeaderLabel x={22} y={68} text="طوبة تربة" term="متماسكة ومغمورة" side="left" length={140} delay={90} size={38} />
          <LeaderLabel x={74} y={34} text="فقاعات هوائيّة" term="دليل الهواء في التّربة" side="right" length={150} delay={300} size={38} active={frame >= 300} />
          <div style={{ position: "absolute", right: 30, top: 8, opacity: fadeIn(frame, 380) }}>
            <SpeedBadge label="زمن حقيقي ×1" delay={380} />
          </div>
        </div>
        <div style={{ fontFamily: F.body, fontSize: 36, color: C.text.secondary, textAlign: "center", opacity: fadeIn(frame, 560) }}>
          الفقاعات الصّاعدة خرجت من مسام التّربة إلى السّطح
        </div>
      </div>
    </LabShell>
  );
};

export const S11_PROCESS_META = {
  id: "composantes-du-sol-s11-process",
  durationInFrames: 735,
  component: S11Process as unknown as React.FC<Record<string, unknown>>,
  description: "الكشف عن الهواء بالفقاعات — process (24.5 ث)",
};
