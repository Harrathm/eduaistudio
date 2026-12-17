import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, FONTS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Card, Fade, Headline, expo } from "./kit";

/**
 * S25 — سجل التكبير (15.5 ث / 465 إطاراً): رقم التكبير يُكتب بجانب رسم
 * الخلية في دفتر الملاحظات؛ والرقم المحفور ×10 على العدسة العينية يبرز.
 */
export const S25Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const writeT = expo(frame, 180, 110);
  const engraveT = expo(frame, 300, 26);
  const pageT = expo(frame, 24, 20);

  return (
    <SceneShell chapter="قوة التكبير والتوثيق" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="سجل التكبير بجانب كل رسم" kicker="سجل التكبير" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              {/* دفتر الملاحظات */}
              <Card delay={16} style={{ width: 820 }} pad={SPACING.l}>
                <div style={{ opacity: pageT }}>
                  <svg width={740} height={470} viewBox="0 0 740 470" style={{ overflow: "visible" }}>

                    {/* الصفحتان */}
                    <rect x={30} y={30} width={340} height={410} rx={10} fill={COLORS.bg.raised} stroke={COLORS.panel.border} strokeWidth={2.5} />
                    <rect x={370} y={30} width={340} height={410} rx={10} fill={COLORS.panel.fill} stroke={COLORS.panel.border} strokeWidth={2.5} />
                    <line x1={370} y1={30} x2={370} y2={440} stroke={COLORS.panel.border} strokeWidth={4} />
                    {/* سطور الكتابة */}
                    {[110, 160, 210, 260].map((y) => (
                      <g key={y} stroke={alpha(COLORS.text.primary, 0.35)} strokeWidth={3} strokeLinecap="round">
                        <line x1={70} y1={y} x2={300} y2={y} />
                        <line x1={420} y1={y} x2={650} y2={y} />
                      </g>
                    ))}
                    {/* رسم الخلية */}
                    <g>
                      <ellipse cx={545} cy={300} rx={105} ry={72} fill="none" stroke={COLORS.orange.o60} strokeWidth={4} />
                      <circle cx={522} cy={308} r={28} fill={COLORS.orange.o60} opacity={0.85} />
                      <circle cx={588} cy={278} r={10} fill={COLORS.bg.deep} opacity={0.7} />
                      <circle cx={500} cy={268} r={8} fill={COLORS.bg.deep} opacity={0.7} />
                    </g>
                    {/* رقم التكبير يُكتب تدريجياً (ظهور متزامن مع القلم) */}
                    <text
                      x={470}
                      y={402}
                      direction="ltr"
                      fill={COLORS.brand.primary}
                      fontSize={64}
                      fontFamily={FONTS.heading}
                      fontWeight={800}
                      opacity={Math.min(1, writeT * 1.5)}
                    >
                      ×40
                    </text>
                    <line
                      x1={470}
                      y1={416}
                      x2={470 + 150 * writeT}
                      y2={416}
                      stroke={COLORS.brand.primary}
                      strokeWidth={4}
                      strokeLinecap="round"
                      opacity={writeT}
                    />
                    {/* قلم */}
                    <g transform={`translate(${452 + 220 * writeT} 372) rotate(-24)`} opacity={writeT < 1 ? 1 : 0}>
                      <rect x={-8} y={-70} width={16} height={86} rx={7} fill={COLORS.orange.o30} />
                      <polygon points="-8,16 8,16 0,34" fill={COLORS.brand.primary} />
                    </g>
                    <text x={200} y={96} textAnchor="middle" fill={COLORS.text.muted} fontSize={28} fontFamily={FONTS.body} fontWeight={600}>
                      ملاحظاتي
                    </text>
                  </svg>
                </div>
              </Card>

              {/* العدسة العينية والرقم المحفور */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, width: 380 }}>
                <svg width={300} height={340} viewBox="0 0 300 340" style={{ overflow: "visible" }}>
                  <rect x={95} y={40} width={110} height={210} rx={16} fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={3.5} />
                  <ellipse cx={150} cy={40} rx={55} ry={16} fill={COLORS.bg.deep} stroke={COLORS.text.secondary} strokeWidth={3} />
                  <circle cx={150} cy={40} r={14} fill={COLORS.bg.raised} stroke={COLORS.orange.o30} strokeWidth={2.5} />
                  <ellipse cx={150} cy={250} rx={55} ry={16} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                  <text
                    x={150}
                    y={162}
                    textAnchor="middle"
                    fill={COLORS.orange.o30}
                    fontSize={52}
                    fontFamily={FONTS.heading}
                    fontWeight={800}
                    opacity={0.35 + 0.65 * engraveT}
                  >
                    ×10
                  </text>
                  {engraveT > 0.05 ? (
                    <rect x={82} y={104} width={136} height={86} rx={10} fill="none" stroke={COLORS.brand.primary} strokeWidth={3} strokeDasharray="8 6" opacity={engraveT} />
                  ) : null}
                </svg>
                <div
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 600,
                    fontSize: 26,
                    color: COLORS.text.secondary,
                    textAlign: "center",
                    opacity: expo(frame, 260, 18),
                  }}
                >
                  الرقم المحفور على العدسة يسهّل الحساب
                </div>
              </div>
            </div>

            <CalloutBadge text="الرسم بلا رقم تكبير ناقص القيمة" icon="zap" tone="info" delay={330} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S25_CONCEPT_META = {
  id: "utilisation-microscope-s25-concept",
  durationInFrames: 465,
  component: S25Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Journal du grossissement : noter ×40 à côté du dessin, oculaire gravé ×10 — concept (15,5 s)",
};
