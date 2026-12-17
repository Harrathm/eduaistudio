import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { domainColor } from "../../theme";
import { LowerThird } from "../../components/LowerThird";

/**
 * S21 — Ressources en description
 * Généré par Unit 4 (Scene Generator) — Remplir les détails visuels.
 *
 * Description visuelle (du storyboard) :
 *   Bandeau « Exercice pratique et fiche méthode en description de cette vidéo » avec icône document, fond Navy, logo EDUAI Learning en petit en haut à gauche, texte crème sur panneau
 *
 * Notes de mouvement :
   Entrée du bandeau par glissement fluide 8 images, puis stabilité jusqu'à la scène suivante, ease-out-expo.
 * Éléments de design (design v2 — folio 06) :
   ctaPill | mascotte | tableauTableau | footerBand
 */

export const S21Outro: React.FC = () => {
  const accent = domainColor("biology");
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 48 }}>
      <SceneShell chapter={null} domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 48 }}>
          <AnimatedTitle
            title="Exercice pratique et fiche méthode en description"
            domain="biology"
          />
          <Icon name="document" size={72} color={accent} delay={12 + 0 * 6} />
          {/* TODO(motion-designer):Implémentez le descriptif visuel ci-dessus avec lesm ci-dessus
               et les transitions fade/fade via TransitionStack
               Direction du texte: ltr (langue du cours fr) — voir AGENTS.md §7 */}
        </div>
      </SceneShell>
    </AbsoluteFill>
  );
};

export const S21_OUTRO_META = {
  id: "creation-cours-en-ligne-s21-outro",
  durationInFrames: 150,
  component: S21Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Ressources en description — outro (5.0 s)",
};