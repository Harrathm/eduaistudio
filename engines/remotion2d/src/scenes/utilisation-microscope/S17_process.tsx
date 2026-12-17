import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Card, Chip, Fade, Headline, Microscope, expo } from "./kit";

/**
 * S17 — الخطوة 3: الرفع حتى الظهور (12 ث / 360 إطاراً): النظر من العينية،
 * الضابط الكبير عكس الاتجاه، والصورة تظهر: ضباب ← شبه واضح ← أوضح.
 */
const SampleShape: React.FC<{ cx: number; cy: number; s: number }> = ({ cx, cy, s }) => {
  const ghost = Math.max(0, 1 - s);
  return (
    <g>
      {[0, 1, 2].map((i) => (
        <ellipse
          key={i}
          cx={cx + (i - 1) * 12 * ghost}
          cy={cy + (i % 2 === 0 ? -1 : 1) * 8 * ghost}
          rx={86}
          ry={58}
          fill="none"
          stroke={COLORS.orange.o60}
          strokeWidth={4}
          opacity={i === 1 ? 1 : ghost * 0.55}
        />
      ))}
      <circle cx={cx - 12} cy={cy + 6} r={26} fill={COLORS.orange.o60} opacity={0.45 + 0.45 * s} />
      <circle cx={cx + 34} cy={cy - 20} r={9} fill={COLORS.bg.deep} opacity={0.35 + 0.5 * s} />
      <circle cx={cx + 16} cy={cy + 30} r={7} fill={COLORS.bg.deep} opacity={0.35 + 0.5 * s} />
      <circle cx={cx - 44} cy={cy - 24} r={7} fill={COLORS.bg.deep} opacity={0.35 + 0.5 * s} />
    </g>
  );
};

export const S17Process: React.FC = () => {
  const frame = useCurrentFrame();
  const appear = expo(frame, 40, 240);
  const s = Math.min(1, expo(frame, 60, 60) * 0.4 + expo(frame, 150, 60) * 0.35 + expo(frame, 240, 60) * 0.25);
  const knobDeg = -appear * 250;
  const overlay = Math.max(0.18, (1 - appear) * 0.94);

  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology">
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="ارفع ببطء حتى ظهور العينة" kicker="الخطوة 3: الرفع حتى الظهور" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              {/* مجال الرؤية كما تراه العين */}
              <Card delay={16} style={{ width: 660 }} pad={SPACING.l}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
                  <div style={{ position: "relative", width: 470, height: 470 }}>
                    <svg width={470} height={470} viewBox="0 0 470 470" style={{ position: "absolute", inset: 0 }}>
                      <circle cx={235} cy={235} r={222} fill={COLORS.orange.o10} stroke={COLORS.orange.o30} strokeWidth={3} />
                      <SampleShape cx={235} cy={235} s={s} />
                      <circle cx={235} cy={235} r={222} fill={COLORS.bg.deep} opacity={overlay} />
                    </svg>
                  </div>
                  <div style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: TEXT_SIZES.label - 4, color: COLORS.text.primary }}>
                    المحضر المجهري في المجال
                  </div>
                  <div style={{ display: "flex", gap: SPACING.m, alignItems: "center" }}>
                    <Chip label="ضباب" delay={70} size={TEXT_SIZES.chip - 2} filled={frame < 150} accent={COLORS.orange.o30} />
                    <Chip label="شبه واضح" delay={160} size={TEXT_SIZES.chip - 2} filled={frame >= 150 && frame < 240} accent={COLORS.orange.o30} />
                    <Chip label="أوضح" delay={250} size={TEXT_SIZES.chip - 2} filled={frame >= 240} accent={COLORS.orange.o30} />
                  </div>
                </div>
              </Card>

              {/* الضابط الكبير عكس الاتجاه */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, width: 430 }}>
                <Card delay={36} style={{ width: 400 }} pad={SPACING.m}>
                  <div style={{ display: "flex", justifyContent: "center", opacity: expo(frame, 36, 18) }}>
                    <Microscope width={270} highlight="bigKnob" bigKnobDeg={knobDeg} beamT={appear * 0.7} />
                  </div>
                </Card>
                <div style={{ display: "flex", alignItems: "center", gap: SPACING.m }}>
                  <SmartArrow direction="up" length={64} color={COLORS.brand.primary} delay={120} thickness={4} label="رفع الأنبوب" />
                  <Chip label="الضابط الكبير: الاتجاه المعاكس" icon="arrow-left" delay={170} size={TEXT_SIZES.chip - 2} />
                </div>
              </div>
            </div>

            <CalloutBadge text="ظهر المحضر في مجال الرؤية" icon="check-circle" tone="success" delay={305} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S17_PROCESS_META = {
  id: "utilisation-microscope-s17-process",
  durationInFrames: 360,
  component: S17Process as unknown as React.FC<Record<string, unknown>>,
  description: "Étape 3 : regard dans l'oculaire, remontée lente jusqu'à l'apparition — process (12 s)",
};
