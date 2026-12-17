import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { EndCard } from "../../components/EndCard";
import { domainColor } from "../../theme";

/**
 * S22 — Écran de fin et abonnement
 * Généré par Unit 4 (Scene Generator) — Remplir les détails visuels.
 *
 * Description visuelle (du storyboard) :
   Écran de fin EDUAI Learning, logo blanc complet + rappel du chapitre, pastille CTA orange #FF6B2B pleine pour Abonnez-vous avec texte Navy 100 (contraste net), bandeau de pied
 *
 * Notes de mouvement :
   Fondu propre et arrêt net sur l'écran de fin, pas de halo, pas de dégradé décoratif, fin nette à 120 s.
 * Éléments de design (design v2 — folio 06) :
   ctaPill | characters | mascot | tabletDashboard | footerBand
 */

export const S22Outro: React.FC = () => {
  const accent = domainColor("biology");
  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 48 }}>
      <SceneShell chapter={null} domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 48 }}>
          <AnimatedTitle
            title="Abonnez-vous à EDUAI Learning"
            domain="biology"
          />
          {/* TODO(motion-designer):Implémentez le descriptif visuel ci-dessus avec lesm ci-dessus
               et les transitions fade/none via TransitionStack
               Direction du texte: ltr (langue du cours fr) — voir AGENTS.md §7 */}
        </div>
      </SceneShell>
    </AbsoluteFill>
  );
};

export const S22_OUTRO_META = {
  id: "creation-cours-en-ligne-s22-outro2",
  durationInFrames: 150,
  component: S22Outro as unknown as React.FC<Record<string, unknown>>,
  description: "Écran de fin et abonnement — outro (5.0 s)",
};