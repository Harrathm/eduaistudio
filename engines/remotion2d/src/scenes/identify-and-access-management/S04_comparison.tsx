import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { ComparisonSplit } from "../../components/ComparisonSplit";
import { MicroCamera } from "../../components/MicroCamera";
import { COLORS, DUR, STAGGER } from "../../theme";

/**
 * S04 — Authentication vs. authorization — separate steps
 * Lesson: identify-and-access-management (en, LTR), chapter C1 — 45.0 s / 1350 frames.
 *
 * Visuel (comparaison) :
 *  - Panneau gauche « Authentication — prove who you are » : icône badge +
 *    trois points de checklist (apparition échelonnée, écart STAGGER = 6 images).
 *  - Panneau droit « Authorization — what you may access » : icône keycard +
 *    trois points (exemple élève / professeur / administrateur).
 *  - Texte à l'écran : "Prove who you are — then check what you may do" (8 mots, LTR,
 *    alignement centré).
 *  - MicroCamera : zoom lent (Ken Burns ≤ 110 %) pour respecter la règle de mouvement
 *    secondaire sur un écran de référence de 45 s.
 *
 * Mouvement (thème v3.8, zéro valeur brute) :
 *  - Panneaux : fondu + glissement (ComparisonSplit), ease-out-expo.
 *  - Checklist : chaque point apparaît avec un décalage STAGGER (6 images).
 *  - Transitions : fondu entrant (in) puis sortant (out), TransitionStack.
 *
 * Identité : COLORS.brand.primary (orange) + COLORS.bg.deep (navy) uniquement,
 * via theme.ts — pas de hex en dur, pas de violet, pas de halo.
 */
export const S04Comparison: React.FC = () => {
  const accent = COLORS.brand.primary;

  const titleDelay = 12;
  const splitDelay = titleDelay + STAGGER * 2; // 24

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* Fondue d'entrée — couvre l'écran puis s'efface (frames 0→DUR.micro) */}
      <TransitionStack kind="fade" direction="in" duration={DUR.micro} />

      <SceneShell
        chapter="Foundations: identity, authentication, authorization"
        dir="ltr"
        showProgress
      >
        {/* Zoom lent sur la majeure partie de la scène : évite le gel visuel */}
        <MicroCamera delay={60} duration={DUR.long * 10}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 44,
              maxWidth: 1120,
            }}
          >
            {/* Texte à l'écran — 8 mots, alignement centré (LTR) */}
            <AnimatedTitle
              title="Prove who you are — then check what you may do"
              align="center"
              delay={titleDelay}
              easing="expo"
              enterFrames={DUR.medium}
            />

            {/* Comparateur Authentication vs Authorization (dir="ltr") */}
            <ComparisonSplit
              dir="ltr"
              delay={splitDelay}
              vsLabel="Distinct steps"
              a={{
                title: "Authentication — prove who you are",
                icon: <Icon name="badge" size={34} color={accent} static />,
                points: [
                  "Password or token",
                  "Fingerprint / biometrics",
                  "Verifies who you are",
                ],
              }}
              b={{
                title: "Authorization — what you may access",
                icon: <Icon name="keycard" size={34} color={accent} static />,
                points: [
                  "Student reads a course",
                  "Teacher edits a course",
                  "Admin manages users",
                ],
              }}
            />
          </div>
        </MicroCamera>
      </SceneShell>

      {/* Fondue de sortie — couvre l'écran et s'opacifie à la fin de la scène */}
      <TransitionStack kind="fade" direction="out" duration={DUR.micro} />
    </AbsoluteFill>
  );
};

export const S04_COMPARISON_META = {
  id: "identify-and-access-management-s04-comparison",
  durationInFrames: 1350,
  component: S04Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "Authentication vs. authorization — separate steps — comparison (45.0 s)",
};
