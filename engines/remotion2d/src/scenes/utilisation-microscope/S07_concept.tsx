import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, domainColor } from "../../theme";
import { Card, Fade, Headline, expo } from "./kit";

/**
 * S07 — الأنظمة الثلاثة المتكاملة (18 ث / 540 إطاراً): ثلاث بطاقات RTL
 * بصري ← إضاءة ← تحريك، أسهم نحو اليسار بينها، ثم شارة «جهاز واحد».
 */
export const S07Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const badgeT = expo(frame, 485, 20);
  const accent = domainColor("biology");
  const systems = [
    { icon: "eye", title: "النظام البصري", lines: ["عدستان وأنبوب بصري", "يكبّر الصورة ويصنع التكبير الأول"], delay: 40 },
    { icon: "sun", title: "نظام الإضاءة", lines: ["مرآة ومائدة", "يمرر الضوء عبر العينة"], delay: 200 },
    { icon: "layers", title: "نظام التحريك", lines: ["ضابطان وقرص معدني", "يقرّب العينة ويوضّح الصورة"], delay: 360 },
  ];

  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
            <Headline title="ثلاثة أنظمة تعمل كجهاز واحد" kicker="الأنظمة الثلاثة المتكاملة" align="center" delay={4} size={TEXT_SIZES.title - 6} />

            <div style={{ display: "flex", alignItems: "stretch", gap: SPACING.m, direction: "rtl" }}>
              {systems.map((s, i) => (
                <React.Fragment key={s.title}>
                  <Card delay={s.delay} accent={accent} style={{ width: 420 }} pad={SPACING.l}>
                    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s, textAlign: "center" }}>
                      <span
                        style={{
                          width: 96,
                          height: 96,
                          borderRadius: "50%",
                          background: COLORS.bg.raised,
                          border: `1.5px solid ${COLORS.panel.border}`,
                          display: "flex",
                          alignItems: "center",
                          justifyContent: "center",
                        }}
                      >
                        <Icon name={s.icon} size={56} color={accent} static />
                      </span>
                      <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.subtitle - 2, color: COLORS.text.primary }}>
                        {s.title}
                      </div>
                      {s.lines.map((l) => (
                        <div key={l} style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 26, lineHeight: 1.4, color: COLORS.text.secondary }}>
                          {l}
                        </div>
                      ))}
                    </div>
                  </Card>
                  {i < systems.length - 1 ? (
                    <div style={{ display: "flex", alignItems: "center" }}>
                      <SmartArrow direction="left" length={76} color={accent} delay={470 + i * 20} thickness={4} />
                    </div>
                  ) : null}
                </React.Fragment>
              ))}
            </div>

            <div
              style={{
                padding: "12px 36px",
                borderRadius: RADIUS.pill,
                background: accent,
                color: COLORS.text.onBrand,
                fontFamily: FONTS.heading,
                fontWeight: 800,
                fontSize: TEXT_SIZES.label - 2,
                opacity: badgeT,
                transform: `translateY(${(1 - badgeT) * 14}px)`,
              }}
            >
              جهاز واحد متكامل
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S07_CONCEPT_META = {
  id: "utilisation-microscope-s07-concept",
  durationInFrames: 540,
  component: S07Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Les trois systèmes intégrés : optique, éclairage, déplacement — concept (18 s)",
};
