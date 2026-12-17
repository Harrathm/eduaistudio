import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, SPACING, TEXT_SIZES, alpha, domainColor } from "../../theme";
import { Card, Fade, Headline, expo } from "./kit";

/**
 * S10 — لماذا عينة رفيعة؟ (18 ث / 540 إطاراً): المجهر يعمل بالضوء المنقول —
 * شعاع عبر عينة رفيعة شفافة يصل إلى عين رمزية ومجال مضيء، وعينة سميكة
 * تحجب الشعاع فيبقى المجال مظلماً. (العينة الرفيعة يميناً: أول ما يُقرأ RTL.)
 */
const BeamPanel: React.FC<{
  title: string;
  dark: boolean;
  beamDelay: number;
  accent: string;
}> = ({ title, dark, beamDelay, accent }) => {
  const frame = useCurrentFrame();
  const beamT = expo(frame, beamDelay, dark ? 60 : 100);
  const sampleH = dark ? 74 : 16;
  const panelT = expo(frame, beamDelay - 50, 20);

  return (
    <Card delay={beamDelay - 50} accent={dark ? COLORS.panel.border : accent} style={{ width: 620 }} pad={SPACING.l}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, opacity: panelT }}>
        <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.subtitle - 2, color: COLORS.text.primary }}>
          {title}
        </div>
        <svg width={480} height={400} viewBox="0 0 480 400" style={{ overflow: "visible" }}>
          {/* مصدر الضوء */}
          <circle cx={240} cy={42} r={26} fill={COLORS.orange.o60} stroke={COLORS.brand.primary} strokeWidth={3} />
          <g stroke={COLORS.orange.o60} strokeWidth={4} strokeLinecap="round">
            {[0, 60, 120, 180, 240, 300].map((a) => {
              const rad = (a * Math.PI) / 180;
              return (
                <line
                  key={a}
                  x1={240 + 34 * Math.cos(rad)}
                  y1={42 + 34 * Math.sin(rad)}
                  x2={240 + 46 * Math.cos(rad)}
                  y2={42 + 46 * Math.sin(rad)}
                />
              );
            })}
          </g>
          {/* الشعاع */}
          <line
            x1={240}
            y1={74}
            x2={240}
            y2={dark ? 196 : 340}
            stroke={COLORS.brand.primary}
            strokeWidth={6}
            strokeLinecap="round"
            pathLength={1}
            strokeDasharray="1"
            strokeDashoffset={1 - beamT}
          />
          {/* العينة */}
          <rect
            x={120}
            y={196}
            width={240}
            height={sampleH}
            rx={5}
            fill={dark ? COLORS.orange.o60 : alpha(COLORS.orange.o30, 0.55)}
            stroke={dark ? COLORS.orange.o60 : COLORS.orange.o30}
            strokeWidth={2.5}
          />
          {[170, 220, 275, 320].map((x, i) => (
            <circle key={x} cx={x} cy={196 + sampleH / 2 + (i % 2 === 0 ? -6 : 7)} r={5} fill={COLORS.bg.deep} opacity={dark ? 0.75 : 0.45} />
          ))}
          {/* مجال الرؤية */}
          <circle
            cx={240}
            cy={330}
            r={46}
            fill={dark ? COLORS.bg.deep : COLORS.orange.o10}
            stroke={dark ? COLORS.text.muted : COLORS.orange.o30}
            strokeWidth={3}
          />
          {dark ? (
            <text x={240} y={392} textAnchor="middle" fill={COLORS.text.muted} fontSize={25} fontFamily={FONTS.body} fontWeight={700}>
              المجال مظلم
            </text>
          ) : null}
        </svg>
        <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
          <Icon name="eye" size={54} color={dark ? COLORS.text.muted : accent} static />
          <span style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: 25, color: COLORS.text.secondary }}>
            {dark ? "لا يصل الضوء إلى العين" : "يصل الضوء إلى العين"}
          </span>
        </div>
      </div>
    </Card>
  );
};

export const S10Concept: React.FC = () => {
  const accent = domainColor("biology");
  return (
    <SceneShell chapter="التحضير والإعداد" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="الضوء يخترق عينة رفيعة شفافة" kicker="لماذا عينة رفيعة؟" align="center" delay={4} size={TEXT_SIZES.title - 8} />
            <div style={{ display: "flex", gap: SPACING.l, direction: "rtl" }}>
              <BeamPanel title="عينة رفيعة شفافة" dark={false} beamDelay={110} accent={accent} />
              <BeamPanel title="عينة سميكة تحجب الضوء" dark beamDelay={280} accent={accent} />
            </div>
            <CalloutBadge text="الضوء منقول عبر العينة" icon="sun" tone="info" delay={430} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S10_CONCEPT_META = {
  id: "utilisation-microscope-s10-concept",
  durationInFrames: 540,
  component: S10Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Pourquoi un échantillon fin : lumière transmise contre champ obscurci — concept (18 s)",
};
