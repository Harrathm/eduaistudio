import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Card, Fade, Headline, expo } from "./kit";

/**
 * S20 — مركز مجال الرؤية (16 ث / 480 إطاراً): عند التكبير الأقوى تُقصّ
 * أطراف المشهد — عينة على الحافة تضيع، وعينة في المركز تبقى كاملة.
 */
const FieldPanel: React.FC<{
  title: string;
  centered: boolean;
  zoomDelay: number;
  zoomDur: number;
  badge: string;
  badgeTone: "danger" | "success";
}> = ({ title, centered, zoomDelay, zoomDur, badge, badgeTone }) => {
  const frame = useCurrentFrame();
  const z = expo(frame, zoomDelay, zoomDur);
  const scale = centered ? 1 + 0.7 * z : 1 + 1.5 * z;

  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
      <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.subtitle - 4, color: COLORS.text.primary }}>{title}</div>
      <svg width={460} height={460} viewBox="0 0 460 460" style={{ overflow: "visible" }}>
        <defs>
          <clipPath id={centered ? "field-c" : "field-e"}>
            <circle cx={230} cy={230} r={210} />
          </clipPath>
        </defs>
        <circle cx={230} cy={230} r={210} fill={COLORS.orange.o10} />
        <g clipPath={`url(#${centered ? "field-c" : "field-e"})`}>
          <g transform={`translate(230 230) scale(${scale}) translate(-230 -230)`}>
            {/* نسيج المجال */}
            {[
              { x: 150, y: 150 },
              { x: 300, y: 160 },
              { x: 230, y: 300 },
              { x: 330, y: 300 },
            ].map((p, i) => (
              <circle key={i} cx={p.x} cy={p.y} r={16} fill={COLORS.orange.o60} opacity={0.55} />
            ))}
            {/* العينة المستهدفة */}
            <g transform={`translate(${230 + (centered ? 0 : 150)} 230)`}>
              <ellipse cx={0} cy={0} rx={56} ry={40} fill="none" stroke={COLORS.brand.primary} strokeWidth={5} />
              <circle cx={-8} cy={4} r={19} fill={COLORS.brand.primary} />
              <circle cx={22} cy={16} r={8} fill={COLORS.bg.deep} />
              <circle cx={-26} cy={-14} r={7} fill={COLORS.bg.deep} />
            </g>
          </g>
        </g>
        <circle cx={230} cy={230} r={210} fill="none" stroke={COLORS.orange.o30} strokeWidth={3} />
        {/* علامة المركز */}
        <path d="M214 230 L246 230 M230 214 L230 246" stroke={COLORS.text.muted} strokeWidth={2.5} strokeDasharray="4 4" />
      </svg>
      <CalloutBadge text={badge} tone={badgeTone} delay={zoomDelay + 30} size="s" />
    </div>
  );
};

export const S20Concept: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="ضع عينتك في مركز مجال الرؤية" kicker="مركز مجال الرؤية" align="center" delay={2} size={TEXT_SIZES.title - 10} />
            <Card delay={10} style={{ width: 1560 }} pad={SPACING.l}>
              <div style={{ display: "flex", justifyContent: "space-around", direction: "rtl" }}>
                <FieldPanel title="على الحافة: تضيع عند التكبير" centered={false} zoomDelay={170} zoomDur={55} badge="اختفت من الإطار" badgeTone="danger" />
                <FieldPanel title="في المركز: تبقى كاملة" centered zoomDelay={300} zoomDur={55} badge="تبقى في كل تكبير" badgeTone="success" />
              </div>
            </Card>
            <div style={{ opacity: expo(frame, 380, 20), fontFamily: FONTS.body, fontWeight: 600, fontSize: 27, color: COLORS.orange.o30, textAlign: "center" }}>
              التكبير الأقوى يقصّ أطراف المشهد
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S20_CONCEPT_META = {
  id: "utilisation-microscope-s20-concept",
  durationInFrames: 480,
  component: S20Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Centre du champ visuel : l'échantillon au bord disparaît au fort grossissement — concept (16 s)",
};
