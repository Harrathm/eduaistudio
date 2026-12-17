import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { SummaryMap } from "../../components/SummaryMap";
import { SPACING, TEXT_SIZES } from "../../theme";
import { Chip, Fade, Headline } from "./kit";

/**
 * S28 — خريطة الملخص (38.5 ث / 1155 إطاراً): SummaryMap — أجزاء وأنظمة،
 * إعداد وإضاءة، خمس خطوات، معادلة التكبير — مع رقائق تذكير متدرجة
 * تواكب إيقاع التعليق الصوتي الطويل.
 */
export const S28Summary: React.FC = () => {
  const captions: { label: string; delay: number }[] = [
    { label: "أجزاؤه: عدستان وقرص وضابطان ومرآة ومائدة", delay: 180 },
    { label: "إعداده: اقتران الصغرى وإضاءة كاملة", delay: 420 },
    { label: "خطواته: تثبيت ثم نزول ثم رفع ثم توضيح", delay: 660 },
    { label: "تكبيره: ضرب العينية في الشيئية", delay: 900 },
  ];

  return (
    <SceneShell chapter={null} domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ direction: "rtl" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, paddingTop: 48, direction: "rtl" }}>
            <Headline title="خريطة الدرس: أجزاء، إعداد، خطوات، تكبير" kicker="خريطة الملخص" align="center" delay={2} size={TEXT_SIZES.title - 12} />
            <div style={{ position: "relative", width: 1700, height: 600 }}>
              <SummaryMap
                center="استعمال المجهر الضوئي"
                centerIcon="microscope"
                domain="biology"
                delay={30}
                branches={[
                  { icon: "eye", label: "أجزاء وأنظمة" },
                  { icon: "sun", label: "إعداد وإضاءة" },
                  { icon: "target", label: "خمس خطوات" },
                  { icon: "zap", label: "معادلة التكبير" },
                ]}
              />
            </div>
            <div style={{ display: "flex", gap: SPACING.m, flexWrap: "wrap", justifyContent: "center", maxWidth: 1680 }}>
              {captions.map((c) => (
                <Chip key={c.label} label={c.label} delay={c.delay} size={TEXT_SIZES.chip - 3} />
              ))}
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S28_SUMMARY_META = {
  id: "utilisation-microscope-s28-summary",
  durationInFrames: 1155,
  component: S28Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Carte récapitulative : pièces, préparation, 5 étapes, équation — summary (38,5 s)",
};
