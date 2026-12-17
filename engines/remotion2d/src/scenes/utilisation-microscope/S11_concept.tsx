import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { COLORS, FONTS, TEXT_SIZES, alpha } from "../../theme";
import { Chip, Fade, Headline, expo } from "./kit";

/**
 * S11 — ما هو المحضر المجهري؟ (15.5 ث / 465 إطاراً): ثلاث طبقات تنكشف
 * تباعاً — شريحة زجاجية، عينة رقيقة، غطاء شفاف — ثم تسمية الوحدة كاملة.
 */
export const S11Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const slideT = expo(frame, 20, 20);
  const sampleT = expo(frame, 130, 20);
  const coverT = expo(frame, 240, 20);
  const gapT = expo(frame, 250, 60);

  const layer = (t: number, dy: number) => ({
    opacity: t,
    transform: `translateY(${(1 - t) * 26 + dy * gapT}px)`,
  });

  return (
    <SceneShell chapter="التحضير والإعداد" domain="biology" quiet>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 84 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 20, direction: "rtl" }}>
            <Headline title="شريحة، عينة، غطاء شفاف" kicker="ما هو المحضر المجهري؟" align="center" delay={2} />

            <div style={{ position: "relative", width: 760, height: 560, direction: "rtl" }}>
              <svg width={760} height={560} viewBox="0 0 760 560" style={{ overflow: "visible", position: "absolute", inset: 0 }}>
                {/* الغطاء الشفاف */}
                <g style={layer(coverT, -26) as unknown as React.CSSProperties}>
                  <rect x={300} y={150} width={170} height={110} rx={8} fill={alpha(COLORS.text.primary, 0.16)} stroke={COLORS.text.primary} strokeWidth={3} />
                  <line x1={312} y1={170} x2={360} y2={212} stroke={COLORS.text.primary} strokeWidth={4} strokeLinecap="round" opacity={0.8} />
                </g>
                {/* العينة الرقيقة */}
                <g style={layer(sampleT, -8) as unknown as React.CSSProperties}>
                  <ellipse cx={380} cy={300} rx={100} ry={30} fill={COLORS.orange.o60} stroke={COLORS.orange.o60} strokeWidth={2} />
                  {[330, 365, 400, 432].map((x, i) => (
                    <circle key={x} cx={x} cy={292 + (i % 2) * 16} r={7} fill={COLORS.bg.deep} opacity={0.55} />
                  ))}
                </g>
                {/* الشريحة الزجاجية */}
                <g style={layer(slideT, 10) as unknown as React.CSSProperties}>
                  <rect x={140} y={388} width={480} height={26} rx={8} fill={COLORS.bg.raised} stroke={COLORS.orange.o30} strokeWidth={3} />
                </g>
              </svg>

              <DiagramLabel x={81.6} y={71.4} text="الشريحة الزجاجية" term="(Lame)" side="right" linkLength={70} domain="biology" delay={50} />
              <DiagramLabel x={36.8} y={53.6} text="العينة الرقيقة" term="(Échantillon)" side="left" linkLength={110} domain="biology" delay={150} />
              <DiagramLabel x={61.8} y={36.6} text="الغطاء الشفاف" term="(Lamelle)" side="right" linkLength={110} domain="biology" delay={260} />
              <DiagramLabel x={39.5} y={26.8} text="المحضر المجهري" term="(Préparation microscopique)" side="left" linkLength={120} domain="biology" delay={340} />
            </div>

            <div style={{ opacity: expo(frame, 370, 20), fontFamily: FONTS.body, fontWeight: 600, fontSize: TEXT_SIZES.chip + 2, color: COLORS.orange.o30 }}>
              <Chip label="الوحدة التي تثبت على المائدة" icon="microscope" delay={380} />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S11_CONCEPT_META = {
  id: "utilisation-microscope-s11-concept",
  durationInFrames: 465,
  component: S11Concept as unknown as React.FC<Record<string, unknown>>,
  description: "La préparation microscopique : lame, échantillon, lamelle — concept (15,5 s)",
};
