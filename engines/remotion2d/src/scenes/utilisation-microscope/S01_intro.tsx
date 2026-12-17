import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { SmartArrow } from "../../components/SmartArrow";
import { Icon } from "../../components/Icon";
import { COLORS, SPACING, TEXT_SIZES, alpha, domainColor } from "../../theme";
import { Chip, Fade, expo } from "./kit";

/**
 * S01 — افتتاحية (12 ث / 360 إطاراً): قطرة ماء يميناً تنكشف فيها خلايا
 * دقيقة يساراً بسهم RTL، ثم العنوان «استعمال المجهر الضوئي».
 * الألوان من الثيم حصراً (charte 2026 navy/orange) — لا بنفسجي ولا أخضر.
 */
export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const accent = domainColor("biology");
  const dropT = expo(frame, 4, 26);
  const cellT = expo(frame, 96, 20);
  const cell2T = expo(frame, 150, 20);
  const microT = expo(frame, 210, 22);

  return (
    <SceneShell chapter={null} domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 44, direction: "rtl" }}>
            {/* قطرة (يمين) ← خلايا دقيقة (يسار) ← مجهر */}
            <div style={{ display: "flex", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
              <div
                style={{
                  opacity: dropT,
                  transform: `scale(${1.08 - 0.08 * dropT})`,
                  width: 230,
                  height: 230,
                  borderRadius: "50%",
                  background: COLORS.panel.fill,
                  border: `1.5px solid ${alpha(accent, 0.6)}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                }}
              >
                <Icon name="droplets" size={130} color={accent} static />
              </div>

              <SmartArrow direction="left" length={170} color={accent} delay={80} thickness={4} />

              <div style={{ display: "flex", alignItems: "center", gap: SPACING.m, direction: "rtl" }}>
                <div style={{ opacity: cellT, transform: `scale(${0.7 + 0.3 * cellT})` }}>
                  <Icon name="bacteria" size={110} color={COLORS.orange.o30} static />
                </div>
                <div style={{ opacity: cell2T, transform: `scale(${0.7 + 0.3 * cell2T})` }}>
                  <Icon name="cell" size={110} color={COLORS.orange.o60} static />
                </div>
                <SmartArrow direction="left" length={110} color={accent} delay={190} thickness={4} />
                <div style={{ opacity: microT, transform: `scale(${0.7 + 0.3 * microT})` }}>
                  <Icon name="microscope" size={150} color={accent} static />
                </div>
              </div>
            </div>

            <AnimatedTitle
              title="استعمال المجهر الضوئي"
              subtitle="عالم خفي ينتظر من يفتحه"
              align="center"
              domain="biology"
              size={TEXT_SIZES.title + 8}
              delay={170}
            />

            <div style={{ display: "flex", gap: SPACING.m, direction: "rtl" }}>
              <Chip label="قطرة ماء واحدة" term="(Goutte d'eau)" icon="droplets" delay={245} accent={accent} />
              <Chip
                label="المجهر الضوئي"
                term="(Microscope optique)"
                icon="microscope"
                delay={275}
                accent={accent}
                filled
              />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S01_INTRO_META = {
  id: "utilisation-microscope-s01-intro",
  durationInFrames: 360,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Ouverture : une goutte d'eau cache un monde microbiens — intro (12 s)",
};
