import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ChapterCard } from "../../components/ChapterCard";
import { Fade } from "./kit";

/**
 * S09 — فاصل الفصل الثاني (6.5 ث / 195 إطاراً): ChapterCard رقم 02
 * «التحضير والإعداد» بنفس قالب S03 للاتساق.
 */
export const S09Concept: React.FC = () => {
  return (
    <SceneShell chapter="التحضير والإعداد" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <ChapterCard
            number="02"
            title="التحضير والإعداد"
            subtitle="الفصل الثاني: قبل أول مراقبة"
            icon="flask-conical"
            domain="biology"
          />
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S09_CONCEPT_META = {
  id: "utilisation-microscope-s09-concept",
  durationInFrames: 195,
  component: S09Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Intercalaire chapitre 02 : التحضير والإعداد — concept (6,5 s)",
};
