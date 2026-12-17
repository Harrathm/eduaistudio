import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { domainColor } from "../../theme";

/**
 * S20 — Appel à l'action synthèse
 * Généré par Unit 4 (Scene Generator) — Remplir les détails visuels.
 *
 * Description visuelle (du storyboard) :
 *   Trois appels à l'action en gras « Concevez, produisez, déployez » avec sous-titre « Votre cours en ligne commence maintenant » en crème, fond Navy 100, polices Playfair Display / I
 *
 * Notes de mouvement :
   Apparition des trois verbes successivement avec stagger 6 images, puis le sous-titre, pas de rebond, fondu propre en sortie.
 * Éléments de design (design v2 — folio 05) :
   scoreCard (gabarit)
 */

export const S20Summary: React.FC = () => {
  const accent = domainColor("biology");
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 48 }}>
      <SceneShell chapter={null} domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 48 }}>
          <AnimatedTitle
            title="Concevez, produisez, déployez"
            domain="biology"
          />
          {/* TODO(motion-designer):Implémentez le descriptif visuel ci-dessus avec lesm ci-dessus
               et les transitions fade/fade via TransitionStack
               Direction du texte: ltr (langue du cours fr) — voir AGENTS.md §7 */}
        </div>
      </SceneShell>
    </AbsoluteFill>
  );
};

export const S20_SUMMARY_META = {
  id: "creation-cours-en-ligne-s20-summary4",
  durationInFrames: 150,
  component: S20Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Appel à l'action synthèse — summary (5.0 s)",
};