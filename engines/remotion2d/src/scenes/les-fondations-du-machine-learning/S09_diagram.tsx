import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { LowerThird } from "../../components/LowerThird";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Fade, Headline, ML_SAMPLES, ScatterPlot, expo } from "./kit";

const POINTS = ML_SAMPLES.map((s, i) => ({
  x: s.taille,
  y: s.poids,
  cls: s.classe,
  delay: i * 4,
}));

const LegendDot: React.FC<{ color: string; label: string; square?: boolean }> = ({ color, label, square }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
    <div
      style={{
        width: 14,
        height: 14,
        borderRadius: square ? 2 : "50%",
        background: color,
      }}
    />
    <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 21, color: COLORS.text.secondary }}>
      {label}
    </span>
  </div>
);

/**
 * S09 — Visualisation : frontière de décision et clusters.
 *
 * Deux panneaux, mêmes axes Taille / Poids et exactement les mêmes points :
 * à gauche la classification supervisée trace une frontière droite explicite
 * entre chats et chiens ; à droite les mêmes points, sans couleur de classe,
 * sont regroupés par deux ellipses implicites. « Même données, questions
 * différentes ». Direction LTR (supervisé à gauche).
 */
export const S09Diagram: React.FC = () => {
  const frame = useCurrentFrame();

  const rightT = expo(frame, 440, 26);

  return (
    <SceneShell dir="ltr" chapter="Apprentissage non-supervisé et visualisation" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.m,
              direction: "ltr",
            }}
          >
            <Headline
              kicker="Visualisation"
              title="Frontière explicite ou clusters découverts"
              align="center"
              delay={4}
              size={TEXT_SIZES.subtitle}
            />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
              {/* Panneau supervisé */}
              <div
                style={{
                  width: 700,
                  padding: SPACING.s,
                  background: COLORS.panel.fill,
                  border: `1.5px solid ${alpha(COLORS.brand.primary, 0.55)}`,
                  borderRadius: RADIUS.l,
                  opacity: expo(frame, 60, 26),
                }}
              >
                <div
                  style={{
                    display: "flex",
                    alignItems: "baseline",
                    gap: 10,
                    padding: "4px 6px 10px",
                  }}
                >
                  <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 32, color: COLORS.text.primary }}>
                    Supervisé
                  </span>
                  <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 21, color: COLORS.orange.o60 }}>
                    frontière explicite
                  </span>
                </div>
                <ScatterPlot
                  width={660}
                  height={392}
                  xLabel="Taille"
                  yLabel="Poids"
                  points={POINTS}
                  colorByClass
                  delay={70}
                  boundary={{ from: { x: 96, y: 116 }, to: { x: 100, y: 184 }, delay: 220 }}
                />
                <div style={{ display: "flex", gap: SPACING.m, padding: "10px 6px 2px" }}>
                  <LegendDot color={COLORS.orange.o30} label="Chat" />
                  <LegendDot color={COLORS.brand.primary} label="Chien" square />
                  <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted }}>
                    régions de prédiction
                  </span>
                </div>
              </div>

              {/* Flèche centrale */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 }}>
                <SmartArrow direction="right" length={70} color={COLORS.orange.o60} delay={500} thickness={3} />
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 600,
                    fontSize: 18,
                    color: COLORS.text.muted,
                    opacity: expo(frame, 520, 20),
                  }}
                >
                  même donnée
                </span>
              </div>

              {/* Panneau non-supervisé */}
              <div
                style={{
                  width: 700,
                  padding: SPACING.s,
                  background: COLORS.panel.fill,
                  border: `1.5px solid ${COLORS.panel.border}`,
                  borderRadius: RADIUS.l,
                  opacity: rightT,
                  transform: `translateY(${(1 - rightT) * 20}px)`,
                }}
              >
                <div
                  style={{
                    display: "flex",
                    alignItems: "baseline",
                    gap: 10,
                    padding: "4px 6px 10px",
                  }}
                >
                  <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 32, color: COLORS.text.primary }}>
                    Non-supervisé
                  </span>
                  <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: 21, color: COLORS.orange.o60 }}>
                    clusters implicites
                  </span>
                </div>
                <ScatterPlot
                  width={660}
                  height={392}
                  xLabel="Taille"
                  yLabel="Poids"
                  points={POINTS}
                  delay={450}
                  clusters={[
                    // Retimé sur la voix : « clusters » à 17,2 s (516 f) → totaux 520 f / 550 f
                    { cx: 89.5, cy: 134, rx: 6, ry: 11, tint: COLORS.orange.o60, delay: 70 },
                    { cx: 105, cy: 158, rx: 6, ry: 14.5, tint: COLORS.brand.primary, delay: 100 },
                  ]}
                />
                <div style={{ display: "flex", gap: SPACING.m, padding: "10px 6px 2px" }}>
                  <LegendDot color={COLORS.text.muted} label="aucune classe" />
                  <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted }}>
                    deux groupes découverts
                  </span>
                </div>
              </div>
            </div>

            <div
              style={{
                fontFamily: FONTS.heading,
                fontWeight: 700,
                fontSize: 30,
                color: COLORS.text.primary,
                /* fade-out dès 900 f (modèle S11) : disparu avant le LowerThird (1030 f) */
                opacity: expo(frame, 830, 24) * (1 - expo(frame, 900, 24)),
              }}
            >
              Même données, questions différentes
            </div>
          </div>
        </AbsoluteFill>

        <LowerThird
          title="Frontière explicite | Structure découverte"
          subtitle="avec des axes nommés dans les deux cas"
          icon="target"
          domain="biology"
          side="left"
          delay={1030}
        />
      </Fade>
    </SceneShell>
  );
};

export const S09_DIAGRAM_META = {
  id: "S09-diagram",
  durationInFrames: 1245,
  component: S09Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Visualisation : frontière de décision et clusters — diagram (41.5 ث)",
};
