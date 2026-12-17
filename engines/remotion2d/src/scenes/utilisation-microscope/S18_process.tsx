import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Card, Fade, Headline, expo } from "./kit";

/**
 * S18 — الخطوة 4: التوضيح الدقيق (11.5 ث / 345 إطاراً): ثلاث ضربات قصيرة
 * متتابعة بالضابط الصغير — الصورة من ضبابية إلى حادة، ثم «ضبط مثالي».
 */
export const S18Process: React.FC = () => {
  const frame = useCurrentFrame();
  const s1 = expo(frame, 55, 28);
  const s2 = expo(frame, 145, 28);
  const s3 = expo(frame, 235, 28);
  const s = Math.min(1, (s1 + s2 + s3) / 3);
  const knobDeg = s * 135;
  const ghost = 1 - s;

  const pulses = [55, 145, 235];

  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology">
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="التوضيح: الضابط الصغير حركة قصيرة" kicker="الخطوة 4: التوضيح الدقيق" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              {/* المجال: من ضبابي إلى حاد */}
              <Card delay={14} style={{ width: 640 }} pad={SPACING.l}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
                  <svg width={470} height={400} viewBox="0 0 470 400" style={{ overflow: "visible" }}>
                    <circle cx={235} cy={200} r={185} fill={COLORS.orange.o10} stroke={COLORS.orange.o30} strokeWidth={3} />
                    {[0, 1, 2, 3].map((i) => (
                      <g key={i} opacity={i === 0 ? 1 : ghost * 0.5} transform={`translate(${(i - 1.5) * 14 * ghost} ${(i % 2 ? -1 : 1) * 9 * ghost})`}>
                        <ellipse cx={235} cy={200} rx={118} ry={82} fill="none" stroke={COLORS.orange.o60} strokeWidth={i === 0 ? 5 : 3} />
                        <circle cx={212} cy={208} r={36} fill={COLORS.orange.o60} opacity={0.5 + 0.4 * s} />
                        <circle cx={282} cy={176} r={13} fill={COLORS.bg.deep} opacity={0.4 + 0.5 * s} />
                        <circle cx={262} cy={238} r={10} fill={COLORS.bg.deep} opacity={0.4 + 0.5 * s} />
                        <circle cx={188} cy={180} r={9} fill={COLORS.bg.deep} opacity={0.4 + 0.5 * s} />
                      </g>
                    ))}
                  </svg>
                  <div style={{ display: "flex", gap: SPACING.m }}>
                    {pulses.map((p, i) => {
                      const active = frame >= p && frame < p + 80;
                      return (
                        <span
                          key={p}
                          style={{
                            padding: "8px 26px",
                            borderRadius: 999,
                            background: active ? COLORS.brand.primary : COLORS.panel.fill,
                            border: `1.5px solid ${COLORS.brand.primary}`,
                            color: active ? COLORS.text.onBrand : COLORS.text.secondary,
                            fontFamily: FONTS.body,
                            fontWeight: 700,
                            fontSize: 24,
                          }}
                        >
                          ضربة {i + 1}
                        </span>
                      );
                    })}
                  </div>
                </div>
              </Card>

              {/* الضابط الصغير: أقواس قصيرة */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, width: 420 }}>
                <Card delay={30} style={{ width: 380 }} pad={SPACING.l}>
                  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                    <svg width={240} height={240} viewBox="0 0 240 240">
                      <circle cx={120} cy={120} r={86} fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={4} />
                      <g transform={`rotate(${knobDeg} 120 120)`} stroke={COLORS.orange.o30} strokeWidth={9} strokeLinecap="round">
                        <line x1={52} y1={120} x2={188} y2={120} />
                        <line x1={120} y1={52} x2={120} y2={188} />
                      </g>
                      <circle cx={120} cy={120} r={26} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                      <path d="M196 70 A104 104 0 0 1 228 128" fill="none" stroke={COLORS.brand.primary} strokeWidth={6} strokeLinecap="round" />
                    </svg>
                    <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 4, color: COLORS.text.primary }}>
                      الضابط الصغير وحده
                    </div>
                    <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 25, color: COLORS.text.secondary, textAlign: "center" }}>
                      حركة قصيرة متتابعة حتى الوضوح
                    </div>
                  </div>
                </Card>
                <CalloutBadge text="ضبط مثالي" icon="check-circle" tone="success" delay={290} />
              </div>
            </div>

            <div style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: 27, color: COLORS.orange.o30, opacity: expo(frame, 300, 20) }}>
              التوضيح فن التكرار الهادئ
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S18_PROCESS_META = {
  id: "utilisation-microscope-s18-process",
  durationInFrames: 345,
  component: S18Process as unknown as React.FC<Record<string, unknown>>,
  description: "Étape 4 : mise au point fine par petits coups de vis micrométrique — process (11,5 s)",
};
