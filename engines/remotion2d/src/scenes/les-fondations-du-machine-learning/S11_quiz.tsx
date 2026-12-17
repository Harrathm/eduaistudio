import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { QuizCard } from "../../components/QuizCard";
import { LowerThird } from "../../components/LowerThird";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Chip, Fade, Headline, TimerRing, expo } from "./kit";

/**
 * S11 — Quiz : vérification des acquis.
 *
 * Question « Un modèle prédit le prix d'une maison selon sa surface. Quel type
 * d'apprentissage ? » — trois options (A Classification, B Régression,
 * C Renforcement), anneau de compte à rebours de 15 s, puis révélation de B
 * avec le raisonnement « le prix est un nombre continu ». Un seul accent
 * Orange 100 par écran, aucun halo, aucun clignotement.
 * Retimé sur la voix réelle (39 s) : révélation à 425 (« C'est la régression »),
 * chips calées sur leurs phrases, LowerThird sur la phrase du réflexe (950).
 */
export const S11Quiz: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <SceneShell dir="ltr">
      <Fade outFrames={12}>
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
            <Headline kicker="Quiz" title="Vérification des acquis" align="center" delay={2} size={TEXT_SIZES.subtitle} />

            <div style={{ display: "flex", alignItems: "flex-start", gap: SPACING.xl, marginTop: SPACING.s }}>
              <QuizCard
                question="Un modèle prédit le prix d'une maison selon sa surface. Quel type d'apprentissage ?"
                options={["Classification", "Régression", "Renforcement"]}
                correctIndex={1}
                revealAt={425}
                delay={8}
                dir="ltr"
                letters={["A", "B", "C"]}
                explanation="Le prix est un nombre continu, pas une classe."
              />

              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
                {/* 15 s réelles depuis l'apparition (60 → 510 f) ; révélation inchangée à 425 f */}
                <TimerRing seconds={15} from={60} to={510} revealedAt={425} />
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 600,
                    fontSize: 22,
                    color: COLORS.text.muted,
                    opacity: expo(frame, 64, 20),
                  }}
                >
                  secondes
                </span>
              </div>
            </div>

            {/* Le réflexe à garder : regarder la nature de la sortie */}
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.s,
                marginTop: SPACING.xs,
                /* les chips s'effacent avant le LowerThird (950) pour ne pas être masquées */
                opacity: expo(frame, 560, 24) * (1 - expo(frame, 900, 24)),
              }}
            >
              <Chip label="Classification → étiquette discrète" delay={566} size={24} />
              <Chip label="Renforcement → interaction + récompense" delay={730} size={24} />
            </div>
          </div>
        </AbsoluteFill>

        <LowerThird
          title="Régression : sortie continue"
          subtitle="le réflexe : regarder la nature de la sortie attendue"
          icon="activity"
          domain="genetics"
          side="left"
          delay={950}
        />
      </Fade>
    </SceneShell>
  );
};

export const S11_QUIZ_META = {
  id: "S11-quiz",
  durationInFrames: 1170,
  component: S11Quiz as unknown as React.FC<Record<string, unknown>>,
  description: "Quiz : Vérification des acquis — quiz (39.0 ث)",
};
