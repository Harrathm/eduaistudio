import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { LowerThird } from "../../components/LowerThird";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../../theme";
import { Chip, Fade, Headline, MLClass, ScatterPlot, expo, rand } from "./kit";

/** Deux îlots générés de façon déterministe — aucun point n'a d'étiquette de classe */
const gen = rand(7);
const CLUSTERS = [
  { cx: 88.6, cy: 131, cls: "chat" as MLClass, tint: COLORS.orange.o60 },
  { cx: 104.6, cy: 158, cls: "chien" as MLClass, tint: COLORS.brand.primary },
];

const POINTS = CLUSTERS.flatMap((c, ci) =>
  Array.from({ length: 13 }, (_, i) => ({
    x: c.cx + (gen() - 0.5) * 8.5,
    y: c.cy + (gen() - 0.5) * 15,
    cls: c.cls,
    /** position d'origine : dispersée sur tout le plan */
    from: { x: 82 + gen() * 30, y: 118 + gen() * 62 },
    delay: 250 + i * 2 + ci * 3,
  }))
);

/**
 * S08 — Apprentissage non-supervisé : regroupement (clustering).
 *
 * Départ : des points gris sans aucune étiquette de classe. Par attraction
 * (4 s, ease-out-expo — étiré pour la voix réelle 39,5 s) ils forment deux
 * îlots dont les couleurs émergent, puis
 * deux ellipses signalent les deux groupes. Aucune frontière droite.
 * Chips d'algorithmes en stagger 6. Direction LTR.
 */
export const S08Concept: React.FC = () => {
  const frame = useCurrentFrame();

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
              kicker="Apprentissage non-supervisé"
              title="Clustering : découvrir une structure sans étiquettes"
              align="center"
              delay={4}
              size={TEXT_SIZES.subtitle}
            />

            <ScatterPlot
              width={860}
              height={468}
              xLabel="Taille"
              yLabel="Poids"
              points={POINTS}
              delay={90}
              moveFrames={120}
              clusters={CLUSTERS.map((c, i) => ({
                cx: c.cx,
                cy: c.cy,
                rx: 6.5,
                ry: 13,
                tint: c.tint,
                delay: 510 + i * 6,
                label: `Cluster ${i + 1}`,
              }))}
            />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.l }}>
              {["K-means", "DBSCAN", "Clustering hiérarchique"].map((a, i) => (
                <Chip key={a} label={a} delay={340 + i * 6} accent={COLORS.orange.o30} size={24} />
              ))}
              <span
                style={{
                  fontFamily: FONTS.body,
                  fontWeight: 500,
                  fontSize: 23,
                  color: COLORS.text.muted,
                  opacity: expo(frame, 800, 24),
                }}
              >
                segmenter · repérer des anomalies · compresser
              </span>
            </div>
          </div>
        </AbsoluteFill>

        <LowerThird
          title="Pas d'étiquettes → découverte autonome"
          subtitle="deux groupes suggérés par les données"
          icon="eye"
          domain="biology"
          side="left"
          delay={900}
        />
      </Fade>
    </SceneShell>
  );
};

export const S08_CONCEPT_META = {
  id: "S08-concept",
  durationInFrames: 1185,
  component: S08Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Apprentissage non-supervisé : regroupement (clustering) — concept (39.5 ث)",
};
