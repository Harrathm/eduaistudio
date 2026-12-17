import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { COLORS, alpha } from "../../theme";
import { Chip, Fade, Headline, expo } from "./kit";

/**
 * S15 — الخطوة 1: تثبيت المحضر (12.5 ث / 375 إطاراً): المحضر ينزلق على
 * المائدة من اليمين إلى المركز، الماسكان يهبطان لتثبيته، والعينة تقترب
 * من مركز المجال المضيء.
 */
export const S15Process: React.FC = () => {
  const frame = useCurrentFrame();
  const enterT = expo(frame, 30, 60);
  const nudgeT = expo(frame, 230, 50);
  const slideX = (1 - enterT) * 320 + nudgeT * 40;
  const clipT = expo(frame, 150, 18);
  const clipY = (1 - clipT) * -30;

  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology" quiet>
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 80 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18, direction: "rtl" }}>
            <Headline title="ثبّت المحضر على المائدة" kicker="الخطوة 1: تثبيت المحضر" align="center" delay={2} />

            <div style={{ position: "relative", width: 1020, height: 540, direction: "rtl" }}>
              <svg width={1020} height={540} viewBox="0 0 1020 540" style={{ overflow: "visible", position: "absolute", inset: 0 }}>
                {/* عمود المجهر يميناً (سياق) */}
                <rect x={862} y={120} width={62} height={360} rx={10} fill={COLORS.bg.raised} stroke={COLORS.panel.border} strokeWidth={2.5} />
                {/* المجال المضيء تحت فتحة المائدة */}
                <ellipse cx={510} cy={428} rx={126} ry={28} fill={COLORS.brand.primary} opacity={0.85 * enterT} />
                <path d="M510 372 L510 404" stroke={COLORS.brand.primary} strokeWidth={5} strokeLinecap="round" opacity={enterT} />
                {/* المائدة */}
                <rect x={110} y={330} width={800} height={44} rx={10} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                <rect x={840} y={374} width={52} height={64} fill={COLORS.bg.raised} stroke={COLORS.panel.border} strokeWidth={2} />
                <ellipse cx={510} cy={352} rx={54} ry={13} fill={COLORS.bg.deep} />
                {/* المحضر ينزلق */}
                <g transform={`translate(${slideX} 0)`}>
                  <rect x={360} y={298} width={300} height={26} rx={6} fill={COLORS.text.secondary} stroke={COLORS.orange.o30} strokeWidth={2.5} />
                  <ellipse cx={470} cy={311} rx={30} ry={10} fill={COLORS.orange.o60} />
                  <rect x={438} y={286} width={64} height={22} rx={4} fill={alpha(COLORS.text.primary, 0.25)} stroke={COLORS.text.primary} strokeWidth={1.5} />
                </g>
                {/* الماسكان يهبطان */}
                <g transform={`translate(0 ${clipY})`} fill={COLORS.orange.o30} stroke={COLORS.orange.o30} strokeWidth={2} opacity={Math.max(clipT, 0.25)}>
                  <path d="M350 330 L350 252 L366 252 L366 284 L404 284 L404 298 L366 298 L366 330 Z" />
                  <path d="M660 330 L660 252 L644 252 L644 284 L606 284 L606 298 L644 298 L644 330 Z" />
                </g>
              </svg>

              <DiagramLabel x={89.2} y={65.2} text="المائدة" side="right" linkLength={60} domain="biology" delay={30} />
              <DiagramLabel x={35.3} y={55.2} text="المحضر المجهري" term="(Préparation)" side="left" linkLength={100} domain="biology" delay={90} />
              <DiagramLabel x={65.7} y={46.7} text="الماسكان" term="(Valets)" side="right" linkLength={90} domain="biology" delay={200} />
            </div>

            <Chip label="يثبت فلا ينزلق أثناء المراقبة" icon="check-circle" delay={265} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S15_PROCESS_META = {
  id: "utilisation-microscope-s15-process",
  durationInFrames: 375,
  component: S15Process as unknown as React.FC<Record<string, unknown>>,
  description: "Étape 1 : placer et fixer la préparation sur la platine — process (12,5 s)",
};
