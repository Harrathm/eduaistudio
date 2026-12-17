import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, SPACING } from "../../theme";
import { Fade, Headline, expo } from "./kit";

/**
 * S16 — الخطوة 2: النزول بحذر (13 ث / 390 إطاراً): مقطع جانبي — الأنبوب
 * ينزل بالضابط الكبير بنظر جانبي حتى تقارب الشيئية الشريحة دون لمسها.
 * النزول سريع ثم يتباطأ (مرحلتان)، والفجوة الأخيرة تُعلَّم بعلامة.
 */
export const S16Process: React.FC = () => {
  const frame = useCurrentFrame();
  const fast = expo(frame, 24, 70);
  const slow = expo(frame, 94, 120);
  const p = Math.min(1, fast * 0.72 + slow * 0.28);
  const tubeY = -(1 - p) * 110;
  const knobDeg = p * 300;
  const gapT = expo(frame, 190, 24);

  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology" quiet>
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 76 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 16, direction: "rtl" }}>
            <Headline title="انزل بنظر جانبي حتى الاقتراب" kicker="الخطوة 2: النزول بحذر" align="center" delay={2} />

            <div style={{ position: "relative", width: 940, height: 540, direction: "rtl" }}>
              <svg width={940} height={540} viewBox="0 0 940 540" style={{ overflow: "visible", position: "absolute", inset: 0 }}>
                {/* عين تنظر من الجانب */}
                <g>
                  <path d="M712 150 Q772 108 832 150 Q772 192 712 150 Z" fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={3} />
                  <circle cx={782} cy={150} r={17} fill={COLORS.brand.primary} />
                  <circle cx={782} cy={150} r={7} fill={COLORS.bg.deep} />
                  <path d="M730 165 L430 352" stroke={COLORS.orange.o30} strokeWidth={3} strokeDasharray="8 7" />
                </g>
                {/* الضابط الكبير يدور */}
                <g>
                  <rect x={120} y={232} width={196} height={16} fill={COLORS.bg.raised} stroke={COLORS.panel.border} strokeWidth={2} />
                  <g transform={`rotate(${knobDeg} 92 240)`} stroke={COLORS.orange.o30} strokeWidth={6} strokeLinecap="round">
                    <line x1={56} y1={240} x2={128} y2={240} />
                    <line x1={92} y1={204} x2={92} y2={276} />
                  </g>
                  <circle cx={92} cy={240} r={46} fill="none" stroke={COLORS.text.secondary} strokeWidth={3} />
                  <circle cx={92} cy={240} r={12} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={2} />
                </g>
                {/* الأنبوب والعدسة الشيئية ينزلان */}
                <g transform={`translate(0 ${tubeY})`}>
                  <rect x={300} y={0} width={104} height={190} fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={3} />
                  <rect x={318} y={186} width={68} height={26} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={2.5} />
                  <polygon points="318,212 386,212 376,344 328,344" fill={COLORS.panel.fill} stroke={COLORS.brand.primary} strokeWidth={3.5} strokeLinejoin="round" />
                  <ellipse cx={352} cy={344} rx={24} ry={7} fill={COLORS.orange.o60} />
                </g>
                {/* فجوة الاقتراب */}
                <g opacity={gapT}>
                  <ellipse cx={352} cy={361} rx={34} ry={8} fill="none" stroke={COLORS.brand.primary} strokeWidth={3} strokeDasharray="6 5" />
                  <path d="M352 352 L352 372" stroke={COLORS.brand.primary} strokeWidth={3} strokeDasharray="4 3" />
                </g>
                {/* المائدة والشريحة */}
                <rect x={150} y={402} width={620} height={32} rx={8} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                <rect x={760} y={434} width={44} height={70} fill={COLORS.bg.raised} stroke={COLORS.panel.border} strokeWidth={2} />
                <rect x={210} y={382} width={330} height={18} rx={5} fill={COLORS.text.secondary} stroke={COLORS.orange.o30} strokeWidth={2.5} />
                <ellipse cx={352} cy={391} rx={26} ry={8} fill={COLORS.orange.o60} />
                <rect x={326} y={372} width={52} height={16} fill="none" stroke={COLORS.text.primary} strokeWidth={1.5} />
                <ellipse cx={352} cy={448} rx={40} ry={10} fill={COLORS.bg.deep} />
              </svg>

              <DiagramLabel x={9.8} y={44.4} text="الضابط الكبير" side="left" linkLength={90} domain="biology" delay={40} />
              <DiagramLabel x={57.4} y={72.2} text="الشريحة الزجاجية" side="right" linkLength={90} domain="biology" delay={120} />
              <DiagramLabel x={37.4} y={63.7} text="العدسة الشيئية" side="left" linkLength={110} domain="biology" delay={200} />
            </div>

            <div style={{ display: "flex", gap: SPACING.m }}>
              <CalloutBadge text="لا تنظر من العينية أثناء النزول" icon="eye" tone="warning" delay={70} />
              <CalloutBadge text="اقتراب دون ملامسة" icon="check-circle" tone="success" delay={215} size="s" />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S16_PROCESS_META = {
  id: "utilisation-microscope-s16-process",
  durationInFrames: 390,
  component: S16Process as unknown as React.FC<Record<string, unknown>>,
  description: "Étape 2 : descente prudente, regard latéral, objectif proche de la lame — process (13 s)",
};
