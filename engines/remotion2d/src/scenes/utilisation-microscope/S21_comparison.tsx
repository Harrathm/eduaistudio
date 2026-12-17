import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ComparisonSplit } from "../../components/ComparisonSplit";
import { SPACING } from "../../theme";
import { Fade, Headline } from "./kit";

/** Knob mini (secteurs) en currentColor — grand pour le macrométrique, petit pour le micrométrique. */
const KnobIcon: React.FC<{ size: number }> = ({ size }) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <circle cx={50} cy={50} r={42} fill="none" stroke="currentColor" strokeWidth={6} />
    <g stroke="currentColor" strokeWidth={7} strokeLinecap="round">
      <line x1={18} y1={50} x2={82} y2={50} />
      <line x1={50} y1={18} x2={50} y2={82} />
    </g>
    <circle cx={50} cy={50} r={13} fill="none" stroke="currentColor" strokeWidth={5} />
  </svg>
);

/**
 * S21 — الضابطان جنباً إلى جنب (14.5 ث / 435 إطاراً): ComparisonSplit —
 * الكبير (Vis macrométrique) يميناً بحركة واسعة، الصغير (Vis micrométrique)
 * يساراً للتوضيح الدقيق.
 */
export const S21Comparison: React.FC = () => {
  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl, width: 1640, direction: "rtl" }}>
            <Headline title="الكبير للتحريك، الصغير للتوضيح" kicker="مقارنة الضابطين" align="center" delay={2} />
            <ComparisonSplit
              a={{
                title: "الضابط الكبير",
                points: ["حركة واسعة وسريعة", "نزول الأنبوب ورفعه", "قبل ظهور العينة"],
                domain: "biology",
                icon: <KnobIcon size={92} />,
              }}
              b={{
                title: "الضابط الصغير",
                points: ["حركة دقيقة قصيرة", "توضيح الصورة فقط", "بعد كل تغيير عدسة"],
                domain: "genetics",
                icon: <KnobIcon size={52} />,
              }}
              vsLabel="مقابل"
              delay={20}
            />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S21_COMPARISON_META = {
  id: "utilisation-microscope-s21-comparison",
  durationInFrames: 435,
  component: S21Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "Comparaison vis macro (mouvement large) vs micro (mise au point fine) — comparison (14,5 s)",
};
