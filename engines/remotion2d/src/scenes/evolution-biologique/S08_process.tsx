import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { KineticTitle } from "../../components/KineticTitle";
import { NodeFlow } from "../../components/NodeFlow";
import { TracePath } from "../../components/TracePath";
import { MicroCamera } from "../../components/MicroCamera";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor, alpha } from "../../theme";

/**
 * S08 — Complexification « déduction » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle (fiche approuvée) :
 *   Flèche ascendante du poisson vers le mammifère montrant l'augmentation
 *   de la complexité des organes homologues ; chaque palier = nœud
 *   Orange 100 numéroté ; texte de déduction en dessous du badge, pas de chevauchement.
 *
 * Note : NodeFlow utilisé avec `delays` calculés à partir des onsets
 * de la voix (primitive motion v3.9). TracePath dessine la flèche
 * de complexification. MicroCamera push-in ≤ 110 % sur le mammifère.
 *
 * Animation (images, theme.ts) :
 *   titre      : KineticTitle 10 → 46 (non utilisée, voir notes)
 *   stations   : NodeFlow 30 → 84 (3 paliers, onsets vocaux)
 *   flèche     : TracePath 60 → 90
 *   microCam   : push-in 60 → 90 sur mammifère
 *   sortie     : fondu 172 → 180
 *
 * Défaut corrigé : texte d'énoncé retiré du positionnement absolute (right: 60, top: 200)
 * qui chevauchait le badge de chapitre et la carte ovale en haut à gauche.
 * Texte déplacé en position statique en dessous du badge.
 */
const BEATS = {
  fadeIn: DUR.micro,
  titleAt: 10,
  stationStart: 30,
  stationStagger: STAGGER,
  arrowAt: 60,
  arrowDur: 30,
  exitAt: 172,
  exitFade: DUR.micro,
} as const;

const TITLE = "Complexification : poisson → mammifère";
const domainAccent = COLORS.brand.primary; // Orange 100

// 3 stations de complexification (H/R/C/M/P allumés par étape)
const STATION_LABELS = ["Niveau 1", "Niveau 2", "Niveau 3"];

export const S08Process: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  return (
    <AbsoluteFill>
      <SceneShell
        chapter="Anatomie comparée — complexification"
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
          <KineticTitle
            title={TITLE}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
            underline
          />

          {/* NodeFlow : 3 stations numérotées activées aux mots de la voix */}
          <NodeFlow
            steps={[
              { label: STATION_LABELS[0] },
              { label: STATION_LABELS[1] },
              { label: STATION_LABELS[2] },
            ]}
            domain="biology"
            dir="ltr"
            delay={BEATS.stationStart}
            delays={[BEATS.stationStart, BEATS.stationStart + STAGGER, BEATS.stationStart + STAGGER * 2]}
            nodeSize={92}
            style={{ color: domainAccent }}
          />

          {/* TracePath : flèche de complexification ascendante */}
          <TracePath
            d="M 300 200 L 300 80"
            width={600}
            height={250}
            viewBox="0 0 600 250"
            color={domainAccent}
            strokeWidth={5}
            delay={BEATS.arrowAt}
            drawDuration={BEATS.arrowDur}
            style={{ position: "absolute", top: 0, left: 0 }}
          />

          {/* MicroCamera push-in ≤ 110 % sur le mammifère (frame 60 → 90) */}
          <MicroCamera
            delay={BEATS.arrowAt}
            duration={30}
            zoomTo={1.1}
            style={{
              width: 300,
              height: 200,
              border: `1.5px solid ${COLORS.panel.border}`,
              borderRadius: "12px",
              background: COLORS.bg.deepest,
              position: "absolute",
              top: 100,
              left: 300,
            }}
          >
            <svg width={300} height={200} viewBox="0 0 300 200" style={{ display: "block" }}>
              {/* Silhouette mammifère simplifiée */}
              <ellipse cx={150} cy={100} rx={80} ry={50} fill={COLORS.bg.surface} stroke={domainAccent} strokeWidth={2} />
              <circle cx={120} cy={80} r={12} fill={domainAccent} />
              <circle cx={180} cy={80} r={12} fill={domainAccent} />
            </svg>
          </MicroCamera>

          {/* Étiquette déduction en position statique sous le badge (plus de chevauchement) */}
          <div
            style={{
              fontFamily: FONTS.body,
              fontSize: TEXT_SIZES.label,
              color: COLORS.text.primary,
              textAlign: "center",
              marginTop: SPACING.xl,
            }}
          >
            Du poisson au mammifère, organes homologues plus complexes =
            preuve d'ancêtre commun.
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S08_PROCESS_META = {
  id: "evolution-biologique-s08-process",
  durationInFrames: 180,
  component: S08Process as unknown as React.FC<Record<string, unknown>>,
  description: "Complexification — déduction (6,0 s, fr, LTR)",
};