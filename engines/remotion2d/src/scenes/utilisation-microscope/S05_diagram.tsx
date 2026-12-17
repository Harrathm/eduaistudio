import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { Fade, Headline, Microscope, expo, type MicroHighlight } from "./kit";

/**
 * S05 — أدوات القيادة والسند (19 ث / 570 إطاراً): schéma p.114 de côté —
 * قاعدة وذراع، الضابط الكبير يدور دورة كاملة، الضابط الصغير قوس قصير،
 * المائدة والماسك. (عنوان الشاشة مصحح: المائدة بدل «منصة» — تعليمات الدرس.)
 */
export const S05Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const highlight: MicroHighlight =
    frame < 90 ? "base" : frame < 160 ? "arm" : frame < 290 ? "bigKnob" : frame < 410 ? "smallKnob" : frame < 480 ? "stage" : "clips";
  const bigKnobDeg = expo(frame, 160, 70) * 360;
  const smallKnobDeg = expo(frame, 290, 50) * 50;

  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology" quiet>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 60 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18, direction: "rtl" }}>
            <Headline title="قاعدة، ذراع، ضابطان ومائدة" kicker="أدوات القيادة والسند" align="center" delay={2} />

            {/* Même conteneur large que S04 (1500) : x% recalculés, microscope 600 centré. */}
            <div style={{ position: "relative", width: 1500, height: 731, direction: "rtl" }}>
              <div style={{ position: "absolute", left: "50%", top: 0, transform: "translateX(-50%)" }}>
                <Microscope width={600} highlight={highlight} bigKnobDeg={bigKnobDeg} smallKnobDeg={smallKnobDeg} />
              </div>
              <DiagramLabel x={43.8} y={91.3} text="القاعدة" term="(Embase)" side="left" linkLength={110} domain="biology" delay={30} />
              <DiagramLabel x={56.3} y={38.5} text="الذراع" term="(Bras)" side="right" linkLength={100} domain="biology" delay={90} />
              {/* Décalage vertical ±20px : les deux cartes (même côté, p.114) ne se recouvrent plus;
                  les points restent dans les cercles des patins (r 36px / 23px affichés). */}
              <div style={{ position: "absolute", inset: 0, transform: "translateY(-34px)" }}>
                <DiagramLabel x={43.1} y={32.7} text="الضابط الكبير" term="(Vis macrométrique)" side="left" linkLength={120} domain="biology" delay={160} />
              </div>
              <div style={{ position: "absolute", inset: 0, transform: "translateY(16px)" }}>
                <DiagramLabel x={43.1} y={43.6} text="الضابط الصغير" term="(Vis micrométrique)" side="left" linkLength={120} domain="biology" delay={290} />
              </div>
              <DiagramLabel x={59.4} y={68.6} text="المائدة" term="(Platine)" side="right" linkLength={70} domain="biology" delay={410} />
              <DiagramLabel x={45.3} y={64.7} text="الماسك" term="(Valets)" side="left" linkLength={110} domain="biology" delay={480} />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S05_DIAGRAM_META = {
  id: "utilisation-microscope-s05-diagram",
  durationInFrames: 570,
  component: S05Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Commandes et support : vis macro/micro, platine, valets (p.114) — diagram (19 s)",
};
