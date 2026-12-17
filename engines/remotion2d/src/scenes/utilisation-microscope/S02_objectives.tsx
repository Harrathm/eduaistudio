import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, domainColor } from "../../theme";
import { Card, Fade, Headline } from "./kit";

/**
 * S02 — بطاقة الأهداف (14 ث / 420 إطاراً): ثلاث بطاقات RTL —
 * تسمية (layers) ← ترتيب (تسلسل نحو اليسار) ← حساب (book-open).
 * كل بطاقة: رقم لاتيني + أيقونة + وظيفة قصيرة (≤12 كلمة).
 */
export const S02Objectives: React.FC = () => {
  const accent = domainColor("biology");
  const goals = [
    { n: "01", icon: "layers", title: "تسمية الأجزاء", desc: "تسمية أجزاء المجهر مع وظيفة كل جزء", delay: 40 },
    { n: "02", icon: "arrow-left", title: "ترتيب الخطوات", desc: "ترتيب خطوات الاستعمال من الإعداد إلى المشاهدة", delay: 170 },
    { n: "03", icon: "book-open", title: "حساب التكبير", desc: "حساب قوة التكبير بالمعادلة الصحيحة", delay: 300 },
  ];

  return (
    <SceneShell chapter={null} domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
            <Headline title="ثلاثة أهداف: تسمية، ترتيب، حساب" kicker="أهداف الدرس" align="center" delay={4} size={TEXT_SIZES.title - 6} />

            <div style={{ display: "flex", gap: SPACING.l, direction: "rtl" }}>
              {goals.map((g) => (
                <Card key={g.n} delay={g.delay} accent={accent} style={{ width: 470 }} pad={SPACING.l}>
                  <div style={{ display: "flex", flexDirection: "column", gap: SPACING.s, alignItems: "flex-start" }}>
                    <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", width: "100%" }}>
                      <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 40, color: accent }}>{g.n}</span>
                      <span
                        style={{
                          width: 84,
                          height: 84,
                          borderRadius: RADIUS.m,
                          background: COLORS.bg.raised,
                          border: `1.5px solid ${COLORS.panel.border}`,
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                        }}
                      >
                        <Icon name={g.icon} size={52} color={accent} static />
                      </span>
                    </div>
                    <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.subtitle - 4, color: COLORS.text.primary }}>
                      {g.title}
                    </div>
                    <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 27, lineHeight: 1.45, color: COLORS.text.secondary }}>
                      {g.desc}
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S02_OBJECTIVES_META = {
  id: "utilisation-microscope-s02-objectives",
  durationInFrames: 420,
  component: S02Objectives as unknown as React.FC<Record<string, unknown>>,
  description: "Carte des objectifs : تسمية، ترتيب، حساب — objectives (14 s)",
};
