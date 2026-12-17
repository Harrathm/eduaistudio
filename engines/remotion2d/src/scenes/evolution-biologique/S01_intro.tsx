import React from "react";
import { AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { HexLattice } from "../../components/HexLattice";
import { Icon } from "../../components/Icon";
import { KineticTitle } from "../../components/KineticTitle";
import { TransitionStack } from "../../components/TransitionStack";
import { Circuit } from "../../components/Circuit";
import { COLORS, DUR, EASING, FONTS, SPACING, STAGGER, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S01 — Générique d'ouverture « Évolution biologique » (fr, LTR, 3,0 s / 90 images à 30 fps).
 *
 * Lecture visuelle (fiche approuvée, charte 2026 anti-slop v3.8) :
 *   fond Navy 100 plat + trame hexagonale discrète (≤ 15 %) qui s'estompe
 *   → tracé circuit qui s'illumine nœud par nœud, dernier nœud Orange 100
 *     posé sur la coiffe de diplômé (icône `graduation-cap`)
 *   → logotype officiel EDUAI Learning (`assets/brand/logo-white.png`) posé
 *     net, centré, sans halo ni pulsation (jamais reconstruit par script)
 *   → titre « Évolution biologique — les preuves », KineticTitle en cascade,
 *     dernier mot actif avec filet orange à la fin du générique
 * Aucun dégradé, ombre ou halo décoratif ; aucune pulsation ; easing unique
 * ease-out-expo.
 *
 * Animation (toutes durées en images, depuis theme.ts) :
 *   trame     : entrée 0→8, sortie 34→52
 *   circuit   : dessin 6→30, nœuds allumés tous les 6 images (dernier à 30)
 *   logotype  : fondu 22→30
 *   titre     : cascade à partir de 42 (dernier mot à 66, filet orange jusqu'à 82)
 *   sortie    : fondu 82→90 (transitions.out = fade)
 */
const BEATS = {
  latticeIn: 0,
  latticeFadeOutAt: 34,
  latticeFadeOutFrames: 18,
  circuitAt: 6,
  circuitDraw: 24,
  nodeStagger: STAGGER,
  logoAt: 22,
  logoFade: DUR.micro,
  titleAt: 42,
  exitAt: 82,
  exitFade: DUR.micro,
} as const;

const LOGO_HEIGHT = 110;
const CAP_SIZE = 96;

// Points du circuit (espace de dessin 820×260). Le dernier nœud (x≈790, y≈235)
// aboutit sur la coiffe de diplômé, calée sous le coin bas-droit du SVG.
const CIRCUIT_POINTS = [
  { x: 60, y: 180 },
  { x: 250, y: 125 },
  { x: 450, y: 85 },
  { x: 640, y: 150 },
  { x: 790, y: 235 },
] as const;

export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const domainAccent = domainColor("biology"); // Orange 100 — accent domaine biologie

  const logoIn = interpolate(frame, [BEATS.logoAt, BEATS.logoAt + BEATS.logoFade], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill>
      <SceneShell
        chapter={null}
        domain="biology"
        dir="ltr"
        quiet
        showLogo={false}
        showProgress={false}
        texture={
          <HexLattice
            maxOpacity={0.10}
            fadeInAt={BEATS.latticeIn}
            fadeInFrames={DUR.micro}
            fadeOutAt={BEATS.latticeFadeOutAt}
            fadeOutFrames={BEATS.latticeFadeOutFrames}
          />
        }
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
          }}
        >
          {/* Circuit + coiffe : le nœud Orange 100 finit sur la coiffe de diplômé */}
          <div
            style={{
              position: "relative",
              width: "100%",
              maxWidth: 960,
              height: 340,
            }}
          >
            <Circuit
              points={CIRCUIT_POINTS}
              width={820}
              height={260}
              viewBox="0 0 820 260"
              delay={BEATS.circuitAt}
              drawDuration={BEATS.circuitDraw}
              nodeStagger={BEATS.nodeStagger}
              activeColor={domainAccent}
              style={{
                position: "absolute",
                top: 40,
                left: "50%",
                transform: "translateX(-50%)",
              }}
            />
            <Icon
              name="graduation-cap"
              size={CAP_SIZE}
              color={COLORS.text.primary}
              static
              style={{
                position: "absolute",
                left: "69.8%",
                top: "80.9%",
                transform: "translate(-50%, -50%)",
              }}
            />
          </div>

          {/* Logotype officiel centré, blanc sur Navy, jamais reconstruit par script */}
          <Img
            src={staticFile("assets/brand/logo-white.png")}
            alt="EDUAI Learning"
            style={{
              height: LOGO_HEIGHT,
              width: "auto",
              display: "block",
              marginTop: 26,
              opacity: logoIn,
            }}
          />

          {/* Titre en cascade ; filet orange tracé après le dernier mot */}
          <KineticTitle
            title="Évolution biologique — les preuves"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.titleAt}
            wordStagger={STAGGER}
          />
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.logoFade} />

      {/* transitions.out = fade : fondu de sortie propre sur les dernières images */}
      <Sequence
        from={durationInFrames - BEATS.exitFade}
        durationInFrames={BEATS.exitFade}
        layout="none"
        name="Sortie — fondu"
      >
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S01_INTRO_META = {
  // Identifiant préfixé par le slug de la leçon (contournement du bug
  // générateur : « S01_intro » contient un underscore interdit par Remotion
  // et entre en collision avec les autres leçons).
  id: "evolution-biologique-s01-intro",
  durationInFrames: 90,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Générique d'ouverture — Évolution biologique (3.0 s, fr, LTR)",
};
