import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ChapterCard } from "../../components/ChapterCard";
import { Fade } from "./kit";

/**
 * S03 — فاصل الفصل الأول (6.5 ث / 195 إطاراً): ChapterCard رقم 01
 * «أجزاء المجهر وأنظمته» + عنوان الشاشة من الستوري بورد.
 */
export const S03Concept: React.FC = () => {
  return (
    <SceneShell chapter="أجزاء المجهر وأنظمته" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <ChapterCard
            number="01"
            title="أجزاء المجهر وأنظمته"
            subtitle="الفصل الأول: الجهاز من الداخل"
            icon="microscope"
            domain="biology"
          />
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S03_CONCEPT_META = {
  id: "utilisation-microscope-s03-concept",
  durationInFrames: 195,
  component: S03Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Intercalaire chapitre 01 : أجزاء المجهر وأنظمته — concept (6,5 s)",
};
