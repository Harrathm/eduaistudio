import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { LowerThird } from "../../components/LowerThird";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, SPACING, TEXT_SIZES } from "../../theme";

/**
 * S07 — Dans le tubule : les cellules de Sertoli (diagram fr, LTR, 28,5 s / 855 images).
 *
 * Lecture visuelle (storyboard) : coupe transversale d'un tubule séminifère au
 * centre — couronne de cellules germinales crème sur plusieurs couches,
 * grandes cellules de Sertoli en orange clair, lumière du tube navy profond.
 * Deux étiquettes à trait fin et ancre orange. À droite, vignette d'un
 * spermatozoïde en trait crème annotée « 50–60 µm » en orange.
 *
 * Mouvement : la couronne se dessine en 16 images, étiquettes en stagger 6 ;
 * coupes internes à 0 s (coupe entière), 8 s (zoom paroi 108 %, les Sertoli se
 * surlignent d'un contour orange sans halo), 18 s (vignette spermatozoïde).
 * Transitions : fade / fade.
 */

const CREAM = COLORS.neutral.creme;
const SERTOLI = COLORS.brand.secondary;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;

const CX = 460;
const CY = 410;
const BEATS = {
  drawIn: 16,
  labelGerm: 26,
  labelSertoli: 32,
  zoomAt: 240,
  zoomTo: 264,
  hlAt: 244,
  vignetteAt: 540,
  vignetteIn: 16,
  exitFade: 8,
} as const;

/** Anneaux de cellules germinales (rayon, rayon de cellule, nombre). */
const LAYERS = [
  { r: 188, cr: 25, n: 14 },
  { r: 238, cr: 28, n: 17 },
  { r: 286, cr: 27, n: 19 },
] as const;
const SERTOLI_ANGLES = [20, 80, 140, 200, 260, 320] as const;

const polar = (deg: number, r: number) => {
  const a = (deg * Math.PI) / 180;
  return { x: CX + r * Math.cos(a), y: CY + r * Math.sin(a) };
};

export const S07Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const ringT = interpolate(frame, [0, BEATS.drawIn], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const zoom = interpolate(frame, [BEATS.zoomAt, BEATS.zoomTo], [1, 1.08], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const hl = interpolate(frame, [BEATS.hlAt, BEATS.hlAt + 14], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const vig = interpolate(frame, [BEATS.vignetteAt, BEATS.vignetteAt + BEATS.vignetteIn], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const cellOpacity = (idx: number) => {
    const start = 3 + (idx % 16);
    return interpolate(frame, [start, start + 9], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  };

  return (
    <AbsoluteFill>
      <SceneShell chapter="Le testicule : de l'organe au tubule" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            gap: 56,
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            transform: `scale(${zoom})`,
            transformOrigin: "30% 50%",
          }}
        >
          {/* Coupe transversale du tubule + étiquettes */}
          <div style={{ position: "relative", width: 920, height: 820, flexShrink: 0, marginLeft: 90 }}>
            <svg width="920" height="820" viewBox="0 0 920 820" style={{ position: "absolute", inset: 0 }}>
              {/* Paroi externe (tracée en 16 images) */}
              <circle
                cx={CX}
                cy={CY}
                r={315}
                fill={SURFACE}
                stroke={CREAM}
                strokeWidth={5}
                pathLength={100}
                strokeDasharray={100}
                strokeDashoffset={100 * (1 - ringT)}
              />
              {/* Lumière du tube (navy profond) */}
              <circle cx={CX} cy={CY} r={165} fill={DEEP} stroke={CREAM} strokeWidth={3} opacity={ringT} />

              {/* Couronne : cellules germinales crème sur trois couches */}
              {LAYERS.map((layer, li) =>
                Array.from({ length: layer.n }, (_, i) => {
                  const deg = (360 / layer.n) * i + li * 9;
                  const p = polar(deg, layer.r);
                  const nuc = polar(deg, layer.r - layer.cr * 0.25);
                  return (
                    <g key={`${li}-${i}`} opacity={cellOpacity(i + li * 17)}>
                      <circle cx={p.x} cy={p.y} r={layer.cr} fill={CREAM} stroke={DEEP} strokeWidth={2.5} />
                      <circle cx={nuc.x} cy={nuc.y} r={layer.cr * 0.34} fill={DEEP} opacity={0.75} />
                    </g>
                  );
                }),
              )}

              {/* Grandes cellules de Sertoli (orange clair, surlignées à la coupe 8 s) */}
              {SERTOLI_ANGLES.map((deg) => {
                const p = polar(deg, 238);
                return (
                  <g key={deg} opacity={cellOpacity(deg)}>
                    <ellipse
                      cx={p.x}
                      cy={p.y}
                      rx={34}
                      ry={82}
                      fill={SERTOLI}
                      stroke={DEEP}
                      strokeWidth={2.5}
                      transform={`rotate(${deg + 90} ${p.x} ${p.y})`}
                    />
                    <ellipse
                      cx={p.x}
                      cy={p.y}
                      rx={34}
                      ry={82}
                      fill="none"
                      stroke={ORANGE}
                      strokeWidth={4.5}
                      opacity={hl}
                      transform={`rotate(${deg + 90} ${p.x} ${p.y})`}
                    />
                  </g>
                );
              })}
            </svg>

            <DiagramLabel x={29} y={33} text="Cellules germinales" side="left" linkLength={90} delay={BEATS.labelGerm} />
            <DiagramLabel x={70} y={31} text="Cellules de Sertoli" side="right" linkLength={100} delay={BEATS.labelSertoli} />
          </div>

          {/* Vignette spermatozoïde (coupe 18 s) */}
          <div
            style={{
              width: 540,
              alignSelf: "center",
              background: COLORS.panel.fill,
              border: `3px solid ${ORANGE}`,
              borderRadius: 18,
              padding: "36px 32px",
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 20,
              opacity: vig,
              transform: `translateY(${(1 - vig) * 22}px)`,
            }}
          >
            <div style={{ alignSelf: "flex-start", opacity: 0.85 }}>
              <Icon name="microscope" size={44} color={CREAM} delay={BEATS.vignetteAt} />
            </div>
            <Icon name="sperm" size={210} color={CREAM} delay={BEATS.vignetteAt + 6} />
            <span
              style={{
                fontFamily: FONTS.heading,
                fontSize: TEXT_SIZES.subtitle,
                fontWeight: 700,
                color: ORANGE,
              }}
            >
              50–60 µm
            </span>
            <span style={{ fontFamily: FONTS.body, fontSize: TEXT_SIZES.chip, color: COLORS.text.secondary }}>
              Tête + flagelle
            </span>
          </div>
        </div>

        <LowerThird
          title="Tubule séminifère"
          subtitle="Cellules germinales · Cellules de Sertoli"
          icon="microscope"
          side="left"
          delay={4}
        />
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />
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

export const S07_DIAGRAM_META = {
  id: "appareil-reproducteur-homme-s07-diagram",
  durationInFrames: 855,
  component: S07Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Dans le tubule : les cellules de Sertoli — diagram (28,5 s)",
};
