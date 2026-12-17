import React from "react";
import { AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S17 — EndCard et passerelle (outro fr, LTR, 10,5 s / 315 images).
 *
 * Lecture visuelle (storyboard) : écran final navy opaque — logotype EDUAI
 * Learning centré, filet orange dessous, pastille CTA orange pleine à texte
 * navy « Abonne-toi », et à droite une carte navy clair « Prochaine leçon :
 * la spermatogenèse ». Bandeau de pied crème discret : « Sciences de la vie
 * et de la Terre — 4e année secondaire ». Aucun halo, aucune ombre, arrêt net
 * sur la dernière image.
 *
 * Mouvement : logotype en fondu 10 images, filet en 12 images, pastille CTA
 * en pop contrôlé 8 images (échelle ease-out-expo, aucun rebond), carte
 * suivante à +18 images ; pas de pulsation ; sortie en fondu 6 images.
 * Transitions : fade in / none (fondu de sortie 6 images intégré).
 *
 * Déviation documentée : EndCard de la bibliothèque empile verticalement
 * logo/CTA/« prochain » sans filet orange, sans carte latérale droite et sans
 * chorégraphie — mise en œuvre sur mesure avec logo-white.png officiel,
 * SceneShell, Icon et TransitionStack.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const ORANGE = COLORS.brand.primary;

const BEATS = {
  logoIn: 10,
  filetAt: 8,
  filetDur: 12,
  ctaAt: 28, // pop contrôlé 8 images
  ctaDur: 8,
  cardAt: 54, // +18 images après le pop CTA
  cardDur: 14,
  footerAt: 80,
  exitFade: 6,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S17Outro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const logoT = fadeIn(frame, 0, BEATS.logoIn);
  const filetT = fadeIn(frame, BEATS.filetAt, BEATS.filetDur);
  const ctaT = fadeIn(frame, BEATS.ctaAt, BEATS.ctaDur);
  const cardT = fadeIn(frame, BEATS.cardAt, BEATS.cardDur);
  const footerT = fadeIn(frame, BEATS.footerAt, 14);

  return (
    <AbsoluteFill>
      <SceneShell domain="biology" dir="ltr" showLogo={false}>
        <div
          style={{
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: 90,
            width: "100%",
          }}
        >
          {/* Bloc principal centré : logotype + filet + CTA */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", width: 900, flexShrink: 0 }}>
            <Img
              src={staticFile("assets/brand/logo-white.png")}
              alt="EDUAI Learning"
              style={{ height: 250, width: "auto", opacity: logoT }}
            />
            {/* Filet orange */}
            <div
              style={{
                width: 440,
                height: 5,
                background: ORANGE,
                borderRadius: 3,
                marginTop: 34,
                transform: `scaleX(${filetT})`,
                transformOrigin: "center",
              }}
            />
            {/* Pastille CTA orange pleine, texte navy — pop contrôlé 8 images */}
            <div
              style={{
                marginTop: 44,
                background: ORANGE,
                borderRadius: 999,
                padding: "20px 58px",
                opacity: ctaT,
                transform: `scale(${0.9 + 0.1 * ctaT})`,
              }}
            >
              <span
                style={{
                  fontFamily: FONTS.heading,
                  fontSize: TEXT_SIZES.label,
                  fontWeight: 700,
                  color: DEEP,
                }}
              >
                Abonne-toi
              </span>
            </div>
          </div>

          {/* Carte « Prochaine leçon » à droite */}
          <div
            style={{
              width: 560,
              flexShrink: 0,
              background: COLORS.panel.fill,
              border: `2px solid ${ORANGE}`,
              borderRadius: 20,
              padding: "36px 40px",
              opacity: cardT,
              transform: `translateX(${(1 - cardT) * 28}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 18 }}>
              <Icon name="graduation-cap" size={42} color={ORANGE} delay={BEATS.cardAt} />
              <span
                style={{
                  fontFamily: FONTS.body,
                  fontSize: TEXT_SIZES.chip,
                  fontWeight: 700,
                  color: ORANGE,
                  letterSpacing: 1,
                }}
              >
                PROCHAINE LEÇON
              </span>
            </div>
            <div style={{ fontFamily: FONTS.heading, fontSize: 46, fontWeight: 700, color: CREAM, lineHeight: 1.2 }}>
              La spermatogenèse
            </div>
            <div style={{ fontFamily: FONTS.body, fontSize: 30, color: COLORS.text.secondary, marginTop: 12, lineHeight: 1.35 }}>
              et son contrôle hormonal
            </div>
          </div>
        </div>

        {/* Bandeau de pied crème */}
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            bottom: 42,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            gap: 14,
            opacity: footerT,
          }}
        >
          <span
            style={{
              fontFamily: FONTS.body,
              fontSize: 27,
              fontWeight: 500,
              color: CREAM,
            }}
          >
            Sciences de la vie et de la Terre — 4e année secondaire
          </span>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={8} />
      <Sequence from={durationInFrames - BEATS.exitFade} durationInFrames={BEATS.exitFade} layout="none" name="Sortie — fondu final">
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S17_OUTRO_META = {
  id: "appareil-reproducteur-homme-s17-outro",
  durationInFrames: 315,
  component: S17Outro as unknown as React.FC<Record<string, unknown>>,
  description: "EndCard et passerelle — outro (10,5 s)",
};
