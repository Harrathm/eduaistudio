import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES } from "../../theme";
import { Chip, Fade, expo, steadyZoom } from "./kit";

/**
 * S01 — Ouverture « Les fondations du machine learning » (générique, ≤ 90 images animées).
 *
 * Visuel : fond navy à plat, logotype officiel EDUAI Learning centré (PNG de la
 * chaîne, statique — aucun halo ni pulsation), titre Playfair blanc, puis badge
 * Orange 100 à texte navy « Module 1 ». Zoom progressif plafonné (≤ 110 %).
 * Direction LTR (cours fr).
 */
export const S01Intro: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const logoT = expo(frame, 0, 24);
  const badgeT = expo(frame, 32, 20);

  return (
    <SceneShell dir="ltr" showProgress={false} showLogo={false}>
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.l,
              direction: "ltr",
              transform: `scale(${steadyZoom(frame, durationInFrames)})`,
            }}
          >
            {/* Logotype officiel — posé net, statique */}
            <Img
              src={staticFile("assets/brand/logo-white.png")}
              alt="EDUAI Learning"
              style={{ height: 168, width: "auto", opacity: logoT }}
            />

            <AnimatedTitle
              title="Les fondations du machine learning"
              subtitle="Apprentissage automatique avec Python"
              align="center"
              size={TEXT_SIZES.title + 6}
              delay={8}
            />

            {/* Badge de module — aplat Orange 100, texte Navy 100 */}
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.s,
                opacity: badgeT,
                transform: `translateY(${(1 - badgeT) * 14}px)`,
              }}
            >
              <div
                style={{
                  padding: `10px 30px`,
                  borderRadius: RADIUS.pill,
                  background: COLORS.brand.primary,
                  fontFamily: FONTS.body,
                  fontWeight: 800,
                  fontSize: TEXT_SIZES.chip,
                  letterSpacing: "0.14em",
                  textTransform: "uppercase",
                  color: COLORS.text.onBrand,
                }}
              >
                Module 1
              </div>
              <Chip label="Série" term="Machine Learning · Python" delay={44} />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S01_INTRO_META = {
  id: "S01-intro",
  durationInFrames: 435,
  component: S01Intro as unknown as React.FC<Record<string, unknown>>,
  description: "Ouverture — Les fondations du machine learning — intro (14.5 ث)",
};
