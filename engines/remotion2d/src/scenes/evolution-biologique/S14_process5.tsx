import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { PhylogenyTree } from "../../components/PhylogenyTree";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S14 — Arbre phylogénétique « A1 et A2 » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Arbre phylogénétique à deux nœuds : A1 ancêtre des trois espèces
 *   (homme, chien, poule), A2 ancêtre de l'homme et du chien uniquement ;
 *   branches qui se construisent aux mots.
 *
 * Animation (images, theme.ts) :
 *   PhylogenyTree : construction nœud par nœud, A1 puis A2 avec pastille Orange 100
 *   labels : étiquettes espèces en bout de branche (ÉpIDidyme, cellules de Sertoli)
 *   sortie : fondu 172 → 180
 *
 * Structure de l'arbre :
 *   racine → A1 (homme, chien, poule) → A2 (homme, chien)
 */
const BEATS = {
  fadeIn: DUR.micro,
  treeAt: 0,
  a1At: 30,
  a2At: 60,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

// Structure de l'arbre phylogénétique :
// racine (id: "root")
//   → A1 (id: "a1", label: "A1 : 3 espèces")
//     → homme (id: "homme")
//     → chien (id: "chien")  
//     → poule (id: "poule")
//   → A2 (id: "a2", label: "A2 : 2 espèces")
//     → homme (déjà existant)
//     → chien (déjà existant)

const NODES = [
  { id: "root", label: "racine", x: 6, y: 50 },
  { id: "a1", label: "A1 : 3 espèces", x: 32, y: 30 },
  { id: "a2", label: "A2 : 2 espèces", x: 52, y: 58 },
  { id: "homme", label: "Homme", x: 80, y: 22 },
  { id: "chien", label: "Chien", x: 80, y: 58 },
  { id: "poule", label: "Poule", x: 80, y: 88 },
] as unknown as { id: string; label: string; x: number; y: number }[];

// Vrai cladogramme : racine → A1 (ancêtre des 3) → A2 (homme+chien) et Poule ;
// A2 → Homme et Chien. (Les arêtes redondantes a1→homme/chien et a2→poule
// des versions précédentes dessinaient une topologie fausse — corrigé 16/12.)
const EDGES = [
  { from: "root", to: "a1", character: "A1" },
  { from: "a1", to: "a2", character: "A2" },
  { from: "a1", to: "poule", character: "" },
  { from: "a2", to: "homme", character: "" },
  { from: "a2", to: "chien", character: "" },
] as unknown as { from: string; to: string; character?: string }[];

export const S14Process: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Arbre phylogénétique"
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
        texture={
          <HexLattice
            maxOpacity={0.10}
            fadeInAt={0}
            fadeInFrames={DUR.micro}
            fadeOutAt={110}
            fadeOutFrames={DUR.short}
          />
        }
      >
        {/* Filigrane arbre phylogénétique — ancêtre commun (≤ 15 %, S02→conclusion) */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            pointerEvents: "none",
            opacity: 0.10,
            zIndex: 1,
          }}
        >
          <svg width="100%" height="100%" viewBox="0 0 1000 600" style={{ display: "block" }}>
            <path
              d="M 500 520 L 500 340 Q 500 280 380 200 T 220 120"
              fill="none"
              stroke={COLORS.brand.primary}
              strokeWidth="2"
              strokeLinecap="round"
              opacity={0.5}
            />
            <path
              d="M 500 340 Q 500 280 620 200 T 780 120"
              fill="none"
              stroke={COLORS.brand.primary}
              strokeWidth="2"
              strokeLinecap="round"
              opacity={0.5}
            />
            <circle
              cx={500}
              cy={520}
              r={10}
              fill={COLORS.brand.primary}
              opacity={0.8}
            />
          </svg>
        </div>

        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            gap: SPACING.l,
          }}
        >
          {/* Titre */}
          <div
            style={{
              fontFamily: FONTS.heading,
              fontWeight: 800,
              fontSize: TEXT_SIZES.title,
              color: COLORS.text.primary,
              textAlign: "center",
            }}
          >
            Arbre phylogénétique — A1 et A2
          </div>

          {/* PhylogenyTree : arbre à deux nœuds A1 et A2 */}
          <PhylogenyTree
            nodes={NODES}
            edges={EDGES}
            rootId="root"
            domain="biology"
            rtl={false}
            delay={BEATS.treeAt}
          />

        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S14_PROCESS_META = {
  id: "evolution-biologique-s14-process5",
  durationInFrames: 180,
  component: S14Process as unknown as React.FC<Record<string, unknown>>,
  description: "Arbre phylogénétique — A1 et A2 (6,0 s, fr, LTR)",
};