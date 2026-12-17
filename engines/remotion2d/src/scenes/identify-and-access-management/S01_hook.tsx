import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { CounterStat } from "../../components/CounterStat";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR } from "../../theme";

/**
 * S01 â€” Hook: 90% of breaches start with stolen credentials
 * IAM lesson â€” en / LTR â€” 12.0 s (360 images)
 *
 * Ouverture Ã  froid sur fond navy : bouclier orange pulsant (sine lente) au centre,
 * compteur 0â†’90 % avec l'Ã©tiquette Â« of breaches start with stolen credentials Â»,
 * titre cinÃ©tique Â« Identity and Access Management â€” Who are you â€” and what may you do? Â»
 * qui apparaÃ®t en fondu. Transitions fade in / fade out (aucune lueur).
 *
 * ConformitÃ© :
 * - Pas de valeur couleur/durÃ©e en dur : thÃ¨me (COLORS, DUR) uniquement.
 * - Texte LTR, â‰¤ 12 mots par Ã©lÃ©ment Ã  l'Ã©cran.
 * - Bouclier : pulsation sine discrÃ¨te (Â±5 %) sur toute la scÃ¨ne, demandÃ©e par le storyboard.
 */
export const S01Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const accent = COLORS.brand.primary;

  // Pulsation lente du bouclier : ~2 cycles sur la scÃ¨ne, amplitude Â±5 %.
  const pulse = 1 + 0.05 * Math.sin((frame / Math.max(1, durationInFrames)) * Math.PI * 4);

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", gap: 40 }}>
      <SceneShell chapter={null} dir="ltr" showProgress={true}>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: 40,
          }}
        >
          {/* Titre cinÃ©tique : entrÃ©e spring, texte LTR centrÃ© (accroche, 4 + 8 mots) */}
          <AnimatedTitle
            title="Identity and Access Management"
            subtitle="Who are you â€” and what may you do?"
            align="center"
            delay={10}
            easing="spring"
          />
          {/* Bouclier au centre : pulsation sine lente + entrÃ©e pop du composant Icon */}
          <div style={{ transform: `scale(${pulse})` }}>
            <Icon name="shield" size={100} color={accent} delay={20} />
          </div>
          {/* Compteur 0 â†’ 90 % sur ~60 images + Ã©tiquette (7 mots) */}
          <CounterStat
            to={90}
            suffix="%"
            label="of breaches start with stolen credentials"
            countFrames={60}
            delay={30}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile navy qui se lÃ¨ve en dÃ©but de scÃ¨ne (frames 0â†’24) */}
      <TransitionStack kind="fade" direction="in" duration={DUR.long} />

      {/* transitions.out = fade : fondu de sortie sur les derniÃ¨res images (auto-positionnÃ©) */}
      <TransitionStack kind="fade" direction="out" duration={DUR.long} />
    </AbsoluteFill>
  );
};

export const S01_HOOK_META = {
  id: "identify-and-access-management-s01-hook",
  durationInFrames: 360,
  component: S01Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Hook: Most breaches start with stolen credentials — hook (12.0 s)",
};

