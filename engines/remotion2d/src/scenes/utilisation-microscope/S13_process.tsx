import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Card, Fade, Headline, Microscope, expo } from "./kit";

/**
 * S13 — الإعداد 2: الإضاءة (11.5 ث / 345 إطاراً): مجال الرؤية ينتقل من
 * الظلام إلى إضاءة ذهبية متساوية أثناء دوران المرآة نحو مصدر الضوء.
 */
const MiniField: React.FC<{ label: string; lit: boolean; delay: number }> = ({ label, lit, delay }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, 16);
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 8, opacity: t }}>
      <div
        style={{
          width: 104,
          height: 104,
          borderRadius: "50%",
          background: lit ? COLORS.orange.o10 : COLORS.bg.deep,
          border: `2px solid ${lit ? COLORS.orange.o30 : COLORS.text.muted}`,
        }}
      />
      <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: 24, color: COLORS.text.secondary }}>{label}</span>
    </div>
  );
};

export const S13Process: React.FC = () => {
  const frame = useCurrentFrame();
  const t = expo(frame, 60, 180);
  const mirrorDeg = -18 + 43 * t;

  return (
    <SceneShell chapter="التحضير والإعداد" domain="biology">
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="أنظر وأحرّك المرآة حتى الإضاءة الكاملة" kicker="الإعداد 2: الإضاءة" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              {/* المجال المجهري */}
              <Card delay={16} style={{ width: 600 }} pad={SPACING.l}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
                  <div style={{ position: "relative", width: 430, height: 430 }}>
                    <div
                      style={{
                        position: "absolute",
                        inset: 0,
                        borderRadius: "50%",
                        background: COLORS.orange.o10,
                        border: `3px solid ${COLORS.orange.o30}`,
                        overflow: "hidden",
                      }}
                    >
                      {/* بقع العينة تظهر مع الضوء */}
                      {t > 0.55
                        ? [
                            { left: "34%", top: "38%" },
                            { left: "52%", top: "55%" },
                            { left: "63%", top: "34%" },
                            { left: "45%", top: "66%" },
                          ].map((p, i) => (
                            <span
                              key={i}
                              style={{
                                position: "absolute",
                                left: p.left,
                                top: p.top,
                                width: 26,
                                height: 26,
                                borderRadius: "50%",
                                background: COLORS.orange.o60,
                                opacity: 0.75 * ((t - 0.55) / 0.45),
                              }}
                            />
                          ))
                        : null}
                    </div>
                    <div
                      style={{
                        position: "absolute",
                        inset: 0,
                        borderRadius: "50%",
                        background: COLORS.bg.deep,
                        opacity: (1 - t) * 0.96,
                      }}
                    />
                  </div>
                  <div style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: TEXT_SIZES.label - 6, color: COLORS.text.primary }}>
                    المجال المجهري
                  </div>
                  <div style={{ display: "flex", gap: SPACING.xl }}>
                    <MiniField label="قبل" lit={false} delay={190} />
                    <MiniField label="بعد" lit delay={230} />
                  </div>
                </div>
              </Card>

              {/* المجهر والمرآة */}
              <Card delay={40} style={{ width: 430 }} pad={SPACING.m}>
                <div style={{ display: "flex", justifyContent: "center" }}>
                  <Microscope width={300} highlight="mirror" mirrorDeg={mirrorDeg} mirrorFace={t > 0.5 ? "concave" : "flat"} beamT={t} beamMode={t > 0.5 ? "concave" : "flat"} showSun />
                </div>
              </Card>
            </div>

            <CalloutBadge text="إضاءة كاملة متساوية بلا ظلال" icon="check-circle" tone="success" delay={255} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S13_PROCESS_META = {
  id: "utilisation-microscope-s13-process",
  durationInFrames: 345,
  component: S13Process as unknown as React.FC<Record<string, unknown>>,
  description: "Préparation 2 : champ microscopique éclairé uniformément — process (11,5 s)",
};
