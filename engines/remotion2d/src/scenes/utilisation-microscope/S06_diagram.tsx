import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { CalloutBadge } from "../../components/CalloutBadge";
import { SPACING } from "../../theme";
import { Fade, Headline, Microscope, expo } from "./kit";

/**
 * S06 — المرآة بوجهيها (17 ث / 510 إطارات): المرآة تدور من الوجه المستوي
 * إلى المقعر تحت المائدة، والشعاع ينعكس ثم يتجمع نحو العينة (p.114).
 */
export const S06Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const rotT = expo(frame, 170, 140);
  const mirrorDeg = -18 + 48 * rotT;
  const concave = frame >= 260;
  const beamT = expo(frame, 280, 120);

  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology" quiet>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 76 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18, direction: "rtl" }}>
            <Headline title="مرآة بوجهين: مستوٍ ومقعر" kicker="نظام الإضاءة" align="center" delay={2} />

            <div style={{ position: "relative", width: 540, height: 658, direction: "rtl" }}>
              <Microscope
                width={540}
                highlight="mirror"
                mirrorDeg={mirrorDeg}
                mirrorFace={concave ? "concave" : "flat"}
                beamT={beamT}
                beamMode={concave ? "concave" : "flat"}
                showSun
              />
              <DiagramLabel x={45} y={80.1} text="المرآة" term="(Miroir)" side="right" linkLength={110} domain="biology" delay={40} />
            </div>

            <div style={{ display: "flex", gap: SPACING.m, direction: "rtl" }}>
              <CalloutBadge text="وجه مستوٍ: يكفي حين يقوى الضوء" icon="sun" tone="info" delay={140} size="s" />
              <CalloutBadge text="وجه مقعر: يجمع الضوء الضعيف" icon="sun" tone="success" delay={300} size="s" />
            </div>
          </div>
          <div style={{ opacity: expo(frame, 400, 20) }} />
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S06_DIAGRAM_META = {
  id: "utilisation-microscope-s06-diagram",
  durationInFrames: 510,
  component: S06Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Miroir plan et concave : réflexion puis concentration (p.114) — diagram (17 s)",
};
