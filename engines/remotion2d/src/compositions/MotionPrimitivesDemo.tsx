import React from "react";
import { AbsoluteFill, Series, useCurrentFrame } from "remotion";
import { ChapterRail } from "../components/ChapterRail";
import { KineticTitle } from "../components/KineticTitle";
import { NodeFlow } from "../components/NodeFlow";
import { ThresholdGauge } from "../components/ThresholdGauge";
import { TracePath } from "../components/TracePath";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../theme";

export const MOTION_DEMO_ID = "MotionPrimitivesDemo";
export const MOTION_DEMO_DURATION = 300; // 10 s × 30 fps

const CHAPTERS = ["Titre", "Stations", "Trajet + jauge"];

const caption: React.CSSProperties = {
  position: "absolute",
  bottom: SPACING.l,
  left: 0,
  right: 0,
  textAlign: "center",
  color: COLORS.text.secondary,
  fontFamily: FONTS.body,
  fontSize: TEXT_SIZES.caption,
  fontWeight: 600,
};

/**
 * MotionPrimitivesDemo — démo des primitives motion v3.9 (TracePath,
 * NodeFlow, ChapterRail, KineticTitle, ThresholdGauge) en séquence de 10 s.
 * Rendu : npx remotion render src/index.tsx MotionPrimitivesDemo out/demo.mp4 --crf=18
 */
export const MotionPrimitivesDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const current = frame < 75 ? 0 : frame < 180 ? 1 : 2;
  const progress = Math.max(
    0,
    Math.min(1, current === 0 ? frame / 75 : current === 1 ? (frame - 75) / 105 : (frame - 180) / 120),
  );
  return (
    <AbsoluteFill style={{ background: COLORS.bg.deep }}>
      <ChapterRail chapters={CHAPTERS} current={current} progress={progress} dir="ltr" showLabel />
      <Series>
        <Series.Sequence durationInFrames={75}>
          <AbsoluteFill
            style={{ alignItems: "center", justifyContent: "center", padding: SPACING.xxl }}
          >
            <KineticTitle title="Les primitives motion" delay={8} />
            <div style={{ ...caption, position: "static", marginTop: SPACING.l }}>
              KineticTitle — cascade de mots + filet tracé
            </div>
          </AbsoluteFill>
        </Series.Sequence>
        <Series.Sequence durationInFrames={105}>
          <AbsoluteFill
            style={{ alignItems: "center", justifyContent: "center", padding: SPACING.xxl }}
          >
            <NodeFlow
              steps={[
                { label: "Analyse", sub: "besoins" },
                { label: "Conception", sub: "objectifs" },
                { label: "Production", sub: "supports" },
                { label: "Évaluation", sub: "itération" },
              ]}
              domain="biology"
              delays={[10, 40, 70, 92]}
              dir="ltr"
            />
            <div style={{ ...caption, position: "static", marginTop: SPACING.xl }}>
              NodeFlow — stations activées aux mots (delays)
            </div>
          </AbsoluteFill>
        </Series.Sequence>
        <Series.Sequence durationInFrames={120}>
          <AbsoluteFill
            style={{
              flexDirection: "row",
              alignItems: "center",
              justifyContent: "center",
              gap: SPACING.xl,
              padding: SPACING.xxl,
            }}
          >
            <TracePath
              d="M 40 430 C 260 180, 430 520, 650 260 S 920 110, 1080 230"
              width={1160}
              height={560}
              delay={10}
              drawDuration={70}
            />
            <ThresholdGauge
              label="Température scrotale"
              value={35}
              min={30}
              max={40}
              threshold={37}
              unit="°C"
              domain="biology"
              delay={25}
              height={260}
            />
            <div style={caption}>TracePath + ThresholdGauge — tracé et seuil animés</div>
          </AbsoluteFill>
        </Series.Sequence>
      </Series>
    </AbsoluteFill>
  );
};
