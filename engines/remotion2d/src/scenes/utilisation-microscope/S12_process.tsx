import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { CalloutBadge } from "../../components/CalloutBadge";
import { COLORS, SPACING } from "../../theme";
import { Fade, Headline, Microscope, expo } from "./kit";

/**
 * S12 — الإعداد 1: الاقتران (11 ث / 330 إطاراً): القرص المعدني يدور
 * حتى تقابل.. العدسة الشيئية الصغرى العدسة العينية؛ خط محاذاة منقط.
 */
export const S12Process: React.FC = () => {
  const frame = useCurrentFrame();
  const rotT = expo(frame, 70, 120);
  const nosepieceDeg = rotT * 50;
  const aligned = frame >= 200;
  const alignT = expo(frame, 200, 24);

  return (
    <SceneShell chapter="التحضير والإعداد" domain="biology" quiet>
      <Fade outFrames={14}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 60 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 14, direction: "rtl" }}>
            <Headline title="أدور القرص: الصغرى تقابل العينية" kicker="الإعداد 1: الاقتران" align="center" delay={2} />

            {/* Conteneur large 1500 (comme S04/S05), microscope 600 centré, axe x=48%. */}
            <div style={{ position: "relative", width: 1500, height: 731, direction: "rtl" }}>
              <div style={{ position: "absolute", left: "50%", top: 0, transform: "translateX(-50%)" }}>
                <Microscope
                  width={600}
                  highlight={aligned ? "objective" : "nosepiece"}
                  objHighlightAngle={50}
                  nosepieceDeg={nosepieceDeg}
                />
              </div>
              {/* خط المحاذاة المحوري */}
              <div
                style={{
                  position: "absolute",
                  left: "calc(48% - 2px)",
                  top: "7%",
                  height: "51%",
                  borderLeft: `4px dashed ${COLORS.brand.primary}`,
                  opacity: alignT,
                }}
              />
              <DiagramLabel x={53.4} y={50.3} text="القرص المعدني" term="(Barillet)" side="right" linkLength={110} domain="biology" delay={40} />
              <DiagramLabel x={48} y={7.4} text="العدسة العينية" term="(Oculaire)" side="left" linkLength={120} domain="biology" delay={60} />
              <DiagramLabel x={48} y={57.7} text="العدسة الشيئية الصغرى" term="(Objectif)" side="left" linkLength={120} domain="biology" delay={215} />
            </div>

            <div style={{ display: "flex", gap: SPACING.m, alignItems: "center" }}>
              <CalloutBadge text="محاذاة محققة" icon="check-circle" tone="success" delay={230} size="s" />
              <CalloutBadge text="تم الاقتران" icon="check-circle" tone="success" delay={260} size="s" />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S12_PROCESS_META = {
  id: "utilisation-microscope-s12-process",
  durationInFrames: 330,
  component: S12Process as unknown as React.FC<Record<string, unknown>>,
  description: "Préparation 1 : rotation du barillet jusqu'à l'alignement — process (11 s)",
};
