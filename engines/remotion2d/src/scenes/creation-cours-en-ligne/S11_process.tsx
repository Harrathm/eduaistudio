import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, FONTS, RADIUS, SPACING, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S11 — Process : « Scénario, puis supports texte-image-vidéo » (fr, LTR, 6,0 s / 180 images).
 *
 * Lecture visuelle : fond Navy 100 plat + titre Playfair blanc centré +
 * trois panneaux opaques « Scénario / Supports (texte, image, vidéo) / Médias »
 * avec icônes caméra (play), son (heart-pulse, remplacement de « microphone »
 * absente du kiosque — écart noté) et vidéo (video). Chaque panneau s'allume
 * séquentiellement, Orange 100 sur Navy, texte crème. Aucun halo.
 *
 * Animation (ease-out-expo, pas de rebond, stagger 6) :
 *   titre : fondu 8 images (frames 2→10) ;
 *   panneaux : allumage séquentiel stagger 6 (frames 12, 18, 24) ;
 *   sortie : fondu frames 172→180.
 */
const PANELS = [
  { label: "Scénario", icon: "play" },
  { label: "Supports", icon: "heart-pulse" },
  { label: "Médias", icon: "video" },
] as const;

const BEATS = {
  titleAt: 2,
  titleFade: DUR.micro, // 8 images
  panel0At: 12,
  panelStep: 6,
  exitFade: DUR.micro, // 8 images
} as const;

const panelOpacity = (frame: number, at: number) =>
  interpolate(frame, [at, at + DUR.micro], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S11Process: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleIn = interpolate(frame, [BEATS.titleAt, BEATS.titleAt + BEATS.titleFade], [0, 1], {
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
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl}px`,
            gap: SPACING.l,
          }}
        >
          {/* Titre — Playfair 72 blanc, centré (4 mots ≤ 12) */}
          <AnimatedTitle
            title="Supports : texte, image, vidéo"
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            easing="expo"
            enterFrames={BEATS.titleFade}
            rise={0}
            underline={false}
            delay={BEATS.titleAt}
          />

          {/* Trois panneaux opaques, allumage séquentiel stagger 6 */}
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.m,
              flexWrap: "wrap",
              justifyContent: "center",
              opacity: titleIn,
            }}
          >
            {PANELS.map((panel, i) => {
              const at = BEATS.panel0At + i * BEATS.panelStep;
              return (
                <div
                  key={panel.label}
                  style={{
                    display: "flex",
                    flexDirection: "column",
                    alignItems: "center",
                    gap: SPACING.s,
                    padding: `${SPACING.s}px ${SPACING.m}px`,
                    background: COLORS.bg.surface,
                    border: `1.5px solid ${COLORS.panel.border}`,
                    borderRadius: RADIUS.m,
                    opacity: panelOpacity(frame, at),
                    transform: `translateY(${(1 - panelOpacity(frame, at)) * 12}px)`,
                  }}
                >
                  <Icon
                    name={panel.icon}
                    size={36}
                    color={COLORS.brand.primary}
                    static
                  />
                  <span
                    style={{
                      color: COLORS.text.secondary,
                      fontSize: TEXT_SIZES.label,
                      fontWeight: 600,
                      fontFamily: FONTS.body,
                    }}
                  >
                    {panel.label}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève sur les 8 premières images */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />

      {/* transitions.out = fade : fondu sur les 8 dernières images */}
      <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S11_PROCESS_META = {
  id: "creation-cours-en-ligne-s11-process2",
  durationInFrames: 180,
  component: S11Process as unknown as React.FC<Record<string, unknown>>,
  description: "Process : Scénario, puis supports texte-image-vidéo (6.0 s, fr, LTR)",
};
