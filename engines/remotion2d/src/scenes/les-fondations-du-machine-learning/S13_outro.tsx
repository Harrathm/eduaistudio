import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { EndCard } from "../../components/EndCard";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, SPACING } from "../../theme";
import { Chip, Fade, expo } from "./kit";

/**
 * S13 — Outro / EndCard.
 *
 * Logotype officiel, CTA d'abonnement en pastille Orange 100 pleine, carte
 * « La suite : les algorithmes concrets » et rappel de partage. Teasing
 * volontairement générique (aucun nom d'algorithme avancé, aucune année ni
 * numéro inventés). Fondu de sortie, aucune pulsation lumineuse.
 */
export const S13Outro: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <SceneShell dir="ltr" showLogo={false} showProgress={false}>
      <Fade inFrames={20} outFrames={24}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.m,
              direction: "ltr",
            }}
          >
            <EndCard
              dir="ltr"
              lessonTitle="Les fondations du machine learning"
              cta="S'abonner à EDUAI Learning"
              nextLesson="les algorithmes concrets"
              nextLessonLabel="La suite :"
              footer="Partage la vidéo avec ta section."
            />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.s, marginTop: SPACING.s }}>
              <Icon name="graduation-cap" size={34} color={COLORS.orange.o60} delay={300} />
              <Chip label="Régression" delay={310} size={24} />
              <Chip label="Classification" delay={322} size={24} />
              <Chip label="Clustering" delay={334} size={24} />
            </div>

            <div
              style={{
                fontFamily: FONTS.heading,
                fontWeight: 700,
                fontSize: 30,
                color: COLORS.text.secondary,
                opacity: expo(frame, 560, 26),
              }}
            >
              De quel côté de la frontière ?
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S13_OUTRO_META = {
  id: "S13-outro",
  durationInFrames: 690,
  component: S13Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Outro : EndCard — outro (23.0 ث)",
};
