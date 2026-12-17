import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { ComparisonSplit } from "../../components/ComparisonSplit";
import { DiagramLabel } from "../../components/DiagramLabel";
import { LowerThird } from "../../components/LowerThird";
import { SmartArrow } from "../../components/SmartArrow";
import { TransitionStack } from "../../components/TransitionStack";
import { Icon } from "../../components/Icon";
import { COLORS, DUR } from "../../theme";

/**
 * S03 — Foundations: identity, authentication, authorization (IAM — EN, LTR).
 *
 * Écran partagé (ComparisonSplit) :
 *   gauche = badge d'identité vérifié au portail (identification + authentification)
 *   droite  = carte-clé qui n'ouvre que certaines portes (autorisation).
 *
 * Quatre DiagramLabels (stagger officiel de 6 images) désignent le badge, le
 * portail, la carte et les portes ; un SmartArrow trace le parcours
 * badge → portail ; un LowerThird rappelle la distinction « qui vous êtes /
 * ce que vous pouvez faire ». Un zoom lent continu (1 → 1,03, ≤ 110 %) sur
 * toute la scène évite tout gel statique > 2,5 s (règle anti-slop v3.8).
 *
 * Tous les textes : ≤ 12 mots par élément. Direction LTR, flèches vers la
 * droite. Aucune valeur couleur en dur : jetons de theme.ts uniquement.
 */
export const S03Concept: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // Mouvement secondaire continu (Ken Burns lent, linéaire, ≤ 110 %).
  const zoom = interpolate(frame, [0, durationInFrames], [1, 1.03], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const accent = COLORS.brand.primary;

  // Calages (images) — l'entrée (0-40) laisse passer le TransitionStack slide.
  const T_DELAY = 40;
  const SPLIT_DELAY = 110;
  const ARROW_DELAY = 190;
  const LABEL_DELAY = 250; // premier DiagramLabel, puis +STAGGER (6) chacun
  const LOWER_DELAY = 300;

  const badge = (
    <svg width="44" height="44" viewBox="0 0 24 24" style={{ display: "block" }}>
      <rect x="2" y="4" width="20" height="16" rx="3" fill="none" stroke={accent} strokeWidth="2" strokeLinejoin="round" />
      <circle cx="12" cy="10" r="3" fill={COLORS.text.primary} />
      <path d="M 6 16 L 18 16" stroke={accent} strokeWidth="2" strokeLinecap="round" />
    </svg>
  );

  const keycard = (
    <svg width="44" height="44" viewBox="0 0 24 24" style={{ display: "block" }}>
      <rect x="2" y="4" width="20" height="16" rx="2" fill="none" stroke={accent} strokeWidth="2" strokeLinejoin="round" />
      <rect x="4" y="6" width="6" height="5" rx="1" fill={COLORS.text.primary} />
      <path d="M 12 14 L 12 18 M 16 14 L 16 18" stroke={COLORS.text.secondary} strokeWidth="2" strokeLinecap="round" />
    </svg>
  );

  const gate = (
    <svg width="150" height="110" viewBox="0 0 24 22" style={{ display: "block" }}>
      <path d="M 5 22 L 5 7 M 19 22 L 19 7 M 5 7 L 19 7" stroke={COLORS.text.primary} strokeWidth="3" strokeLinecap="round" />
      <path d="M 9 22 L 9 13 M 15 22 L 15 13" stroke={COLORS.text.secondary} strokeWidth="2" strokeLinecap="round" />
    </svg>
  );

  const doors = (
    <svg width="150" height="110" viewBox="0 0 24 22" style={{ display: "block" }}>
      <rect x="3" y="5" width="9" height="16" rx="1" fill="none" stroke={COLORS.text.primary} strokeWidth="3" />
      <rect x="12" y="5" width="9" height="16" rx="1" fill="none" stroke={COLORS.text.primary} strokeWidth="3" />
      <path d="M 3 14 L 21 14" stroke={accent} strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  );

  // Ancre un graphique (et le point de DiagramLabel) aux coordonnées écran (x, y) %.
  const Marker: React.FC<{ x: number; y: number; children: React.ReactNode }> = ({ x, y, children }) => (
    <div
      style={{
        position: "absolute",
        left: `${x}%`,
        top: `${y}%`,
        transform: "translate(-50%, -50%)",
        pointerEvents: "none",
      }}
    >
      {children}
    </div>
  );

  return (
    <SceneShell chapter="Foundations: identity, authentication, authorization" dir="ltr" showProgress>
      <div
        style={{
          position: "relative",
          transform: `scale(${zoom})`,
          transformOrigin: "center",
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 30,
        }}
      >
        <div style={{ width: "92%", display: "flex", flexDirection: "column", gap: 8 }}>
          <AnimatedTitle
            title="Foundations: identity, authentication, authorization"
            align="left"
            delay={T_DELAY}
            easing="expo"
            enterFrames={DUR.medium}
          />
        </div>

        <ComparisonSplit
          dir="ltr"
          delay={SPLIT_DELAY}
          vsLabel="and"
          a={{
            title: "Identification & Authentication",
            points: ["ID badge presented", "Checked at the gate"],
            icon: badge,
          }}
          b={{
            title: "Authorization",
            points: ["Keycard presented", "Opens specific doors only"],
            icon: keycard,
          }}
        />

        {/* Métaphore visuelle + étiquettes (cadre absolu, zoomé avec la scène) */}
        <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
          <Marker x={20} y={56}>
            {badge}
          </Marker>
          <Marker x={34} y={74}>
            {gate}
          </Marker>
          <Marker x={66} y={56}>
            {keycard}
          </Marker>
          <Marker x={82} y={74}>
            {doors}
          </Marker>

          {/* Parcours badge → portail, de gauche à droite (LTR) */}
          <SmartArrow direction="right" length={160} delay={ARROW_DELAY} color={accent} />

          {/* Quatre labels, révélés avec le suivi officiel de 6 images (stagger) */}
          <DiagramLabel
            x={20}
            y={56}
            text="Identification"
            term="claiming a username"
            side="right"
            delay={LABEL_DELAY}
            dir="ltr"
          />
          <DiagramLabel
            x={34}
            y={74}
            text="Authentication"
            term="password, token, biometrics"
            side="left"
            delay={LABEL_DELAY + 6}
            dir="ltr"
          />
          <DiagramLabel
            x={66}
            y={56}
            text="Authorization"
            term="specific doors only"
            side="left"
            delay={LABEL_DELAY + 12}
            dir="ltr"
          />
          <DiagramLabel
            x={82}
            y={74}
            text="Digital identity"
            term="attributes and credentials"
            side="right"
            delay={LABEL_DELAY + 18}
            dir="ltr"
          />
        </div>

        <LowerThird
          title="Authentication = who you are;"
          subtitle="Authorization = what you may do"
          side="left"
          delay={LOWER_DELAY}
        />
      </div>

      {/* Transitions : entrée en diapositive (slide), sortie en fondu (fade) */}
      <TransitionStack kind="slide" direction="in" duration={T_DELAY} />
      <TransitionStack kind="fade" direction="out" />
    </SceneShell>
  );
};

export const S03_CONCEPT_META = {
  id: "identify-and-access-management-s03-concept",
  durationInFrames: 1335,
  component: S03Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Foundations: identity, authentication, authorization — concept (44.5 s)",
};
