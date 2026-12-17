import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, FONTS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Card, Chip, Fade, Headline, Microscope, expo } from "./kit";

/**
 * S08 — قاعدة الحمل الآمن (16.5 ث / 495 إطاراً): الحمل الصحيح (يد فوق
 * الذراع ويد تحت القاعدة) مقابل الحمل الخاطئ المائل المرفوض.
 */
export const S08Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const wrongT = expo(frame, 300, 24);
  const stableT = expo(frame, 120, 20);

  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="حمل آمن: الذراع فوق والقاعدة تحت" kicker="قاعدة الحمل الآمن" align="center" delay={4} size={TEXT_SIZES.title - 8} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
              {/* الحمل الصحيح — يُقرأ أولاً (يمين RTL) */}
              <Card delay={30} style={{ width: 430 }} pad={SPACING.m}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                  <Chip label="الذراع من فوق" icon="check-circle" accent={COLORS.brand.primary} delay={90} size={TEXT_SIZES.chip - 2} />
                  <SmartArrow direction="down" length={54} color={COLORS.brand.primary} delay={120} thickness={4} />
                  <div style={{ opacity: stableT }}>
                    <Microscope width={250} highlight="arm" />
                  </div>
                  <SmartArrow direction="up" length={54} color={COLORS.brand.primary} delay={170} thickness={4} />
                  <Chip label="القاعدة من تحت" icon="check-circle" accent={COLORS.brand.primary} delay={200} size={TEXT_SIZES.chip - 2} />
                </div>
              </Card>

              {/* القاعدة */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, width: 430 }}>
                <CalloutBadge text="الذراع فوق والقاعدة تحت" icon="alert-triangle" tone="warning" delay={210} />
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 500,
                    fontSize: 28,
                    lineHeight: 1.5,
                    color: COLORS.text.secondary,
                    textAlign: "center",
                    opacity: expo(frame, 280, 20),
                  }}
                >
                  هذه الوضعية تحمي الأجزاء البصرية من السقوط والاهتزاز
                </div>
              </div>

              {/* الحمل الخاطئ */}
              <div style={{ opacity: wrongT, transform: `translateY(${(1 - wrongT) * 18}px)` }}>
                <Card delay={300} accent={alpha(COLORS.state.danger, 0.85)} style={{ width: 380 }} pad={SPACING.m}>
                  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                    <div style={{ position: "relative" }}>
                      <div style={{ transform: "rotate(-9deg)" }}>
                        <Microscope width={210} highlight="eyepiece" />
                      </div>
                      <div
                        style={{
                          position: "absolute",
                          inset: 0,
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                          fontFamily: FONTS.heading,
                          fontWeight: 800,
                          fontSize: 120,
                          color: COLORS.state.danger,
                        }}
                      >
                        ✕
                      </div>
                    </div>
                    <CalloutBadge text="لا يُحمل من الأنبوب" tone="danger" delay={360} size="s" />
                  </div>
                </Card>
              </div>
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S08_CONCEPT_META = {
  id: "utilisation-microscope-s08-concept",
  durationInFrames: 495,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Port sûr : bras au-dessus, base en dessous — concept (16,5 s)",
};
