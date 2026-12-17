import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { FormulaCard } from "../../components/FormulaCard";
import { DiagramLabel } from "../../components/DiagramLabel";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Chip, Fade, Headline, Microscope, expo } from "./kit";
import { useCurrentFrame } from "remotion";

/**
 * S23 — معادلة التكبير (12.5 ث / 375 إطاراً): نص الوثيقة ص114 —
 * قوة تكبير المجهر = قوة تكبير العدسة العينية × قوة تكبير العدسة الشيئية.
 * Le span RTL interne garantit l'ordre de lecture droit→gauche dans FormulaCard (ltr).
 */
export const S23Formula: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneShell chapter="قوة التكبير والتوثيق" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="معادلة التكبير: ضرب بسيط ودقيق" kicker="معادلة التكبير" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
                <FormulaCard
                  formula={
                    <span style={{ direction: "rtl", unicodeBidi: "plaintext", fontSize: 33, lineHeight: 1.5 }}>
                      <span>قوة تكبير المجهر&nbsp;=&nbsp;</span>
                      <span>قوة تكبير&nbsp;</span>
                      <span style={{ color: COLORS.orange.o60, fontWeight: 800 }}>العدسة العينية</span>
                      <span>&nbsp;×&nbsp;قوة تكبير&nbsp;</span>
                      <span style={{ color: COLORS.brand.primary, fontWeight: 800 }}>العدسة الشيئية</span>
                    </span>
                  }
                  caption="حاصل ضرب تكبير العدستين"
                  domain="biology"
                  delay={50}
                />
                <div style={{ display: "flex", gap: SPACING.m, opacity: expo(frame, 210, 20) }}>
                  <Chip label="العدسة العينية" term="(Oculaire)" delay={220} accent={COLORS.orange.o60} />
                  <Chip label="العدسة الشيئية" term="(Objectif)" delay={250} accent={COLORS.brand.primary} />
                </div>
              </div>

              {/* رسم مصغر للعدستين */}
              <div style={{ position: "relative", width: 460, height: 470, direction: "rtl", flexShrink: 0 }}>
                <div style={{ position: "absolute", left: "50%", top: 28, transform: "translateX(-50%)" }}>
                  <Microscope width={340} highlight={frame < 200 ? "eyepiece" : "objective"} />
                </div>
                <DiagramLabel x={46.3} y={12.5} text="العدسة العينية" side="left" linkLength={70} domain="biology" delay={90} />
                <DiagramLabel x={46.3} y={61.1} text="العدسة الشيئية" side="left" linkLength={70} domain="biology" delay={170} />
              </div>
            </div>

            <div
              style={{
                fontFamily: FONTS.body,
                fontWeight: 700,
                fontSize: TEXT_SIZES.chip,
                color: COLORS.orange.o30,
                opacity: expo(frame, 285, 20),
              }}
            >
              دائماً وبلا استثناء
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S23_FORMULA_META = {
  id: "utilisation-microscope-s23-formula",
  durationInFrames: 375,
  component: S23Formula as unknown as React.FC<Record<string, unknown>>,
  description: "Équation du grossissement = oculaire × objectif (doc p.114) — formula (12,5 s)",
};
