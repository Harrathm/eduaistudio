import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ChapterCard } from "../../components/ChapterCard";
import { Fade } from "./kit";

/**
 * S22 — فاصل الفصل الرابع (7.5 ث / 225 إطاراً): ChapterCard رقم 04
 * «قوة التكبير والتوثيق» — سؤال العنوان: كم مرة يكبر؟
 */
export const S22Concept: React.FC = () => {
  return (
    <SceneShell chapter="قوة التكبير والتوثيق" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <ChapterCard
            number="04"
            title="قوة التكبير والتوثيق"
            subtitle="الفصل الرابع: كم مرة يكبر؟"
            icon="zap"
            domain="biology"
          />
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S22_CONCEPT_META = {
  id: "utilisation-microscope-s22-concept",
  durationInFrames: 225,
  component: S22Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Intercalaire chapitre 04 : قوة التكبير والتوثيق — concept (7,5 s)",
};
