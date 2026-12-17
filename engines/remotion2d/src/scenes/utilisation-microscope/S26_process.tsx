import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Card, Fade, Headline, Microscope, expo } from "./kit";

/**
 * S26 — ما بعد المراقبة (16 ث / 480 إطاراً): إعادة كل شيء إلى وضعه —
 * القرص نحو الصغرى، إنزال الأنبوب، إزالة المحضر بحذر — ثم الجهاز مرتباً.
 */
export const S26Process: React.FC = () => {
  const frame = useCurrentFrame();
  const steps = [
    { n: "1", title: "أدور القرص نحو الصغرى" },
    { n: "2", title: "أنزل الأنبوب إلى أسفل" },
    { n: "3", title: "أزيل المحضر بحذر" },
  ];
  const delays = [30, 170, 310];

  return (
    <SceneShell chapter="قوة التكبير والتوثيق" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="أعد كل شيء إلى وضعه الابتدائي" kicker="ما بعد المراقبة" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              {/* خطوات الإعادة */}
              <div style={{ display: "flex", flexDirection: "column", gap: SPACING.m, width: 620 }}>
                {steps.map((s, i) => (
                  <Card key={s.n} delay={delays[i]} style={{ width: 600 }} pad={SPACING.m}>
                    <div style={{ display: "flex", alignItems: "center", gap: SPACING.m }}>
                      <span
                        style={{
                          width: 58,
                          height: 58,
                          borderRadius: "50%",
                          background: COLORS.brand.primary,
                          color: COLORS.text.onBrand,
                          fontFamily: FONTS.heading,
                          fontWeight: 800,
                          fontSize: 28,
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                          flexShrink: 0,
                        }}
                      >
                        {s.n}
                      </span>
                      <span style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: TEXT_SIZES.label - 4, color: COLORS.text.primary }}>
                        {s.title}
                      </span>
                      <span style={{ marginRight: "auto", display: "flex", alignItems: "center" }}>
                        {i === 0 ? (
                          <svg width={76} height={56} viewBox="0 0 76 56">
                            <ellipse cx={38} cy={28} rx={30} ry={12} fill="none" stroke={COLORS.orange.o30} strokeWidth={3.5} />
                            <circle cx={38} cy={28} r={7} fill={COLORS.brand.primary} />
                            <path d="M64 14 A34 20 0 0 1 70 34" fill="none" stroke={COLORS.brand.primary} strokeWidth={3.5} strokeLinecap="round" />
                            <path d="M70 34 L62 30 M70 34 L68 25" stroke={COLORS.brand.primary} strokeWidth={3.5} strokeLinecap="round" />
                          </svg>
                        ) : i === 1 ? (
                          <SmartArrow direction="down" length={64} color={COLORS.brand.primary} delay={delays[i] + 20} thickness={4} />
                        ) : (
                          <Icon name="layers" size={52} color={COLORS.orange.o30} static />
                        )}
                      </span>
                    </div>
                  </Card>
                ))}
              </div>

              {/* الجهاز مرتباً في وضعه الابتدائي */}
              <Card delay={400} accent={alpha(COLORS.state.success, 0.9)} style={{ width: 440 }} pad={SPACING.m}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                  <div style={{ opacity: expo(frame, 410, 18) }}>
                    <Microscope width={290} highlight="objective" objHighlightAngle={50} nosepieceDeg={50} />
                  </div>
                  <div style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: 27, color: COLORS.text.secondary, opacity: expo(frame, 430, 18) }}>
                    العدسة الصغرى في المحور
                  </div>
                </div>
              </Card>
            </div>

            <CalloutBadge text="الجهاز مرتب وجاهز لاستعمال جديد" icon="check-circle" tone="success" delay={440} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S26_PROCESS_META = {
  id: "utilisation-microscope-s26-process",
  durationInFrames: 480,
  component: S26Process as unknown as React.FC<Record<string, unknown>>,
  description: "Après observation : barillet sur la petite, tube descendu, préparation retirée — process (16 s)",
};
