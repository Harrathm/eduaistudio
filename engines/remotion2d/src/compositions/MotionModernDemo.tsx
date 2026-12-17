import React from "react";
import { AbsoluteFill, Series, interpolate, useCurrentFrame } from "remotion";
import { ChapterRail } from "../components/ChapterRail";
import { KineticTitle } from "../components/KineticTitle";
import { NodeFlow } from "../components/NodeFlow";
import { ThresholdGauge } from "../components/ThresholdGauge";
import { TracePath } from "../components/TracePath";
import { COLORS, FONTS, GLASS_CARD, SPACING, SURFACES, TEXT_SIZES } from "../theme";

export const MOTION_MODERN_DEMO_ID = "MotionModernDemo";
export const MOTION_MODERN_DEMO_DURATION = 300; // 10 s × 30 fps

const CHAPTERS = ["Titre", "Stations", "Trajet + jauge"];

/** Carte verre dépoli moderne : translucidité, reflet de bord supérieur, ombre douce large. */
const glassCard: React.CSSProperties = { ...GLASS_CARD, padding: SPACING.xxl };

const caption: React.CSSProperties = {
  textAlign: "center",
  color: COLORS.text.secondary,
  fontFamily: FONTS.body,
  fontSize: TEXT_SIZES.caption,
  fontWeight: 600,
};

/** Enveloppe « mise au point » : flou + échelle qui se résorbent à l'entrée du segment. */
const FocusIn: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const blur = interpolate(frame, [0, 12], [8, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const scale = interpolate(frame, [0, 12], [1.04, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const opacity = interpolate(frame, [0, 8], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill
      style={{
        alignItems: "center",
        justifyContent: "center",
        padding: SPACING.xxl,
        filter: `blur(${blur}px)`,
        transform: `scale(${scale})`,
        opacity,
      }}
    >
      {children}
    </AbsoluteFill>
  );
};

/**
 * MotionModernDemo — variante « réaliste moderne » des primitives v3.9 :
 * fond navy dégradé + halo radial doux, cartes verre dépoli, ombres douces,
 * transitions par mise au point. Démo comparative (charte v4 candidate).
 */
export const MotionModernDemo: React.FC = () => {
  const frame = useCurrentFrame();
  const current = frame < 75 ? 0 : frame < 180 ? 1 : 2;
  const progress = Math.max(
    0,
    Math.min(1, current === 0 ? frame / 75 : current === 1 ? (frame - 75) / 105 : (frame - 180) / 120),
  );
  return (
    <AbsoluteFill
      style={{
        background: SURFACES.gradientNavy,
      }}
    >
      <div
        style={{
          position: "absolute",
          width: 1300,
          height: 1300,
          left: "50%",
          top: "50%",
          transform: "translate(-50%, -50%)",
          background: SURFACES.haloBrand,
          pointerEvents: "none",
        }}
      />
      <ChapterRail chapters={CHAPTERS} current={current} progress={progress} dir="ltr" showLabel />
      <Series>
        <Series.Sequence durationInFrames={75}>
          <FocusIn>
            <div style={{ ...glassCard, textAlign: "center" }}>
              <KineticTitle title="Les primitives motion" delay={8} />
              <div style={{ ...caption, marginTop: SPACING.l }}>
                KineticTitle — carte verre, halo doux, mise au point
              </div>
            </div>
          </FocusIn>
        </Series.Sequence>
        <Series.Sequence durationInFrames={105}>
          <FocusIn>
            <div style={{ ...glassCard, width: "88%" }}>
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
              <div style={{ ...caption, marginTop: SPACING.xl }}>
                NodeFlow — profondeur par carte verre et ombre douce
              </div>
            </div>
          </FocusIn>
        </Series.Sequence>
        <Series.Sequence durationInFrames={120}>
          <FocusIn>
            <div
              style={{
                ...glassCard,
                display: "flex",
                flexDirection: "row",
                alignItems: "center",
                justifyContent: "center",
                gap: SPACING.xl,
                width: "92%",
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
            </div>
            <div style={{ ...caption, marginTop: SPACING.l }}>
              TracePath + ThresholdGauge — parallaxe douce sur carte verre
            </div>
          </FocusIn>
        </Series.Sequence>
      </Series>
    </AbsoluteFill>
  );
};
