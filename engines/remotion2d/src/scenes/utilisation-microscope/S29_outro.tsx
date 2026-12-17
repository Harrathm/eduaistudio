import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { EndCard } from "../../components/EndCard";
import { LowerThird } from "../../components/LowerThird";
import { Icon } from "../../components/Icon";
import { COLORS, SPACING } from "../../theme";
import { Fade, expo } from "./kit";

/**
 * S29 — الخاتمة ودعوة الاشتراك (11 ث / 330 إطاراً): EndCard بالشعار الرسمي
 * + LowerThird سفلي — دخول عند «اشترك» ثم ثبات هادئ حتى النهاية.
 */
export const S29Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const iconT = expo(frame, 30, 16);

  return (
    <SceneShell chapter={null} domain="biology" showProgress={false} showLogo={false}>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, direction: "rtl" }}>
            <div style={{ opacity: iconT, transform: `translateY(${(1 - iconT) * 14}px)` }}>
              <Icon name="microscope" size={92} color={COLORS.brand.primary} static />
            </div>
            <EndCard lessonTitle="استعمال المجهر الضوئي" />
          </div>
          <LowerThird
            title="استعمال المجهر الضوئي — السابع أساسي"
            subtitle="المجهر الضوئي — بوابة العالم الخفي"
            icon="microscope"
            domain="biology"
            delay={170}
          />
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S29_OUTRO_META = {
  id: "utilisation-microscope-s29-outro",
  durationInFrames: 330,
  component: S29Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Outro : EndCard + appel à l'abonnement EDUAI Learning — outro (11 s)",
};
