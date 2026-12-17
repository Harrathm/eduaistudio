import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, FONTS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Chip, Fade, Headline, expo } from "./kit";

/**
 * S19 — الخطوة 5: الانتقال بين العدسات (11.5 ث / 345 إطاراً): القرص المعدني
 * يدور بالتسلسل صغرى ← متوسطة ← كبيرة (F03)، وبعد كل توقف توضيح مصغر
 * بالضابط الصغير. الضابط الكبير بلا استعمال هنا.
 * Tourelle locale : a=+50 صغرى / 0 متوسطة / −50 كبيرة، θ : −50°→0°→+50°
 * (une lentille d'angle a est centrée quand θ = −a, rotation SVG horaire).
 */
export const S19Process: React.FC = () => {
  const frame = useCurrentFrame();
  const rot1 = expo(frame, 70, 60); // صغرى ← متوسطة
  const rot2 = expo(frame, 200, 60); // متوسطة ← كبيرة
  const theta = -50 + 50 * rot1 + 50 * rot2;
  const focus1 = expo(frame, 145, 16) * (1 - expo(frame, 190, 12));
  const focus2 = expo(frame, 275, 16) * (1 - expo(frame, 320, 12));
  const activeStep = frame < 140 ? 0 : frame < 270 ? 1 : 2;
  const settled = (frame >= 140 && frame < 200) || frame >= 270;

  const objectives = [
    { a: 50, len: 48, name: "الصغرى" },
    { a: 0, len: 66, name: "المتوسطة" },
    { a: -50, len: 90, name: "الكبيرة" },
  ];
  const activeAngle = [50, 0, -50][activeStep];

  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology" quiet>
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 70 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14, direction: "rtl" }}>
            <Headline title="صغرى ← متوسطة ← كبيرة بالقرص فقط" kicker="الخطوة 5: الانتقال بين العدسات" align="center" delay={2} size={TEXT_SIZES.title - 12} />

            <div style={{ position: "relative", width: 900, height: 540, direction: "rtl" }}>
              <svg width={900} height={540} viewBox="0 0 900 540" style={{ overflow: "visible", position: "absolute", inset: 0 }}>
                {/* الأنبوب */}
                <rect x={408} y={0} width={84} height={180} fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={3} />
                {/* محور المحاذاة */}
                {settled ? (
                  <path d="M450 30 L450 400" stroke={COLORS.brand.primary} strokeWidth={3.5} strokeDasharray="9 7" opacity={0.9} />
                ) : null}
                {/* القرص المعدني الدوار */}
                <ellipse cx={450} cy={212} rx={205} ry={38} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                <g transform={`rotate(${theta} 450 212)`}>
                  {objectives.map((o) => {
                    const isActive = settled && o.a === activeAngle;
                    return (
                      <g key={o.name} transform={`rotate(${o.a} 450 212)`}>
                        <polygon
                          points={`432,224 468,224 462,${224 + o.len} 438,${224 + o.len}`}
                          fill={COLORS.panel.fill}
                          stroke={isActive ? COLORS.brand.primary : COLORS.text.secondary}
                          strokeWidth={isActive ? 5 : 2.5}
                          strokeLinejoin="round"
                        />
                        <ellipse cx={450} cy={224 + o.len} rx={14} ry={6} fill={COLORS.orange.o60} />
                      </g>
                    );
                  })}
                </g>
                <circle cx={450} cy={212} r={22} fill={COLORS.panel.fill} stroke={COLORS.text.secondary} strokeWidth={3} />
                {/* المائدة والشريحة */}
                <rect x={210} y={436} width={480} height={30} rx={8} fill={COLORS.bg.raised} stroke={COLORS.text.secondary} strokeWidth={3} />
                <rect x={330} y={420} width={240} height={15} rx={4} fill={COLORS.text.secondary} stroke={COLORS.orange.o30} strokeWidth={2} />
                <ellipse cx={450} cy={427} rx={22} ry={7} fill={COLORS.orange.o60} />
                {/* نبضات التوضيح المصغرة */}
                {focus1 > 0.02 || focus2 > 0.02 ? (
                  <g opacity={Math.max(focus1, focus2)}>
                    <circle cx={752} cy={120} r={58} fill={alpha(COLORS.orange.o10, 0.95)} stroke={COLORS.brand.primary} strokeWidth={3} />
                    <ellipse cx={752} cy={120} rx={34} ry={24} fill="none" stroke={COLORS.orange.o60} strokeWidth={3.5} />
                    <circle cx={744} cy={124} r={10} fill={COLORS.orange.o60} />
                  </g>
                ) : null}
                <text x={752} y={56} textAnchor="middle" fill={COLORS.orange.o30} fontSize={25} fontFamily={FONTS.body} fontWeight={700} opacity={Math.max(focus1, focus2)}>
                  يتوضح بالضابط الصغير
                </text>
              </svg>

            </div>

            <div style={{ display: "flex", gap: SPACING.m, alignItems: "center", direction: "rtl" }}>
              <Chip label="الصغرى ×4" delay={8} filled={activeStep === 0} accent={COLORS.brand.primary} />
              <Chip label="المتوسطة ×10" delay={140} filled={activeStep === 1} accent={COLORS.brand.primary} />
              <Chip label="الكبيرة ×40" delay={270} filled={activeStep === 2} accent={COLORS.brand.primary} />
              <CalloutBadge text="الضابط الكبير بلا استعمال هنا" tone="danger" delay={200} size="s" />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S19_PROCESS_META = {
  id: "utilisation-microscope-s19-process",
  durationInFrames: 345,
  component: S19Process as unknown as React.FC<Record<string, unknown>>,
  description: "Étape 5 : rotation du barillet petite→moyenne→grande, refocalisation à chaque arrêt — process (11,5 s)",
};
