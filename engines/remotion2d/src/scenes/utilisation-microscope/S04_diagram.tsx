import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { COLORS } from "../../theme";
import { Fade, Headline, Microscope, expo, type MicroHighlight } from "./kit";

/**
 * S04 — النظام البصري (19.5 ث / 585 إطاراً): schéma p.114 centré —
 * عدسة عينية أعلى، أنبوب، قرص معدني بعدسات شيئية، مسار ضوء صاعد.
 * التسميات بترتيب التعليق الصوتي: عينية ← شيئية ← أنبوب ← قرص.
 */
export const S04Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const highlight: MicroHighlight =
    frame < 200 ? "eyepiece" : frame < 340 ? "objective" : frame < 460 ? "tube" : "nosepiece";
  const beamT = expo(frame, 460, 110);

  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology" quiet>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "flex-start", paddingTop: 60 }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18, direction: "rtl" }}>
            <Headline title="عدستان وقرص: النظام البصري" kicker="النظام البصري" align="center" delay={2} />

            {/* Conteneur large (1500) : les cartes DiagramLabel ne sont pas rétrécies;
                le microscope (600×731) est centré — x% recalculés sur 1500. */}
            <div style={{ position: "relative", width: 1500, height: 731, direction: "rtl" }}>
              <div style={{ position: "absolute", left: "50%", top: 0, transform: "translateX(-50%)" }}>
                <Microscope width={600} highlight={highlight} beamT={beamT} beamMode="flat" />
              </div>
              <DiagramLabel x={48} y={7.4} text="العدسة العينية" term="(Oculaire)" side="right" linkLength={130} domain="biology" delay={60} />
              <DiagramLabel x={46.4} y={26.9} text="الأنبوب البصري" term="(Tube optique)" side="left" linkLength={120} domain="biology" delay={340} />
              <DiagramLabel x={42.5} y={50.3} text="القرص المعدني" term="(Barillet)" side="left" linkLength={110} domain="biology" delay={460} />
              <DiagramLabel x={48} y={62.6} text="العدسة الشيئية" term="(Objectif)" side="right" linkLength={100} domain="biology" delay={200} />
            </div>

            <div
              style={{
                fontSize: 28,
                color: COLORS.orange.o30,
                opacity: expo(frame, 480, 20),
                textAlign: "center",
              }}
            >
              الأنبوب يحفظ المسافة الصحيحة بين العدستين
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S04_DIAGRAM_META = {
  id: "utilisation-microscope-s04-diagram",
  durationInFrames: 585,
  component: S04Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Système optique : oculaire, objectif, tube, barillet (p.114) — diagram (19,5 s)",
};
