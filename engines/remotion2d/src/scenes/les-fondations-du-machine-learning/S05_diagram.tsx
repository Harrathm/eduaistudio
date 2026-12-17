import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { FormulaCard } from "../../components/FormulaCard";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { DataTable, Fade, Headline, expo } from "./kit";

/**
 * S05 — Données d'entraînement : features et labels.
 *
 * Tableau type feuille de calcul (5 exemples : 92/133 Chat, 105/170 Chien,
 * 87/135 Chat, 103/155 Chien, 107/150 Chien), puis un nouvel animal 105/140
 * dont la classe reste « ? ». Le flux va du tableau au modèle, puis à la
 * prédiction « Chien ». FormulaCard rappelle Features (X) → Modèle → Label (y).
 */
export const S05Diagram: React.FC = () => {
  const frame = useCurrentFrame();

  const modelT = expo(frame, 400, 24);
  // Retimé sur la voix réelle : « Il prédit : chien » à 20,6–21,5 s (618–645 f)
  const predT = expo(frame, 620, 26);

  return (
    <SceneShell dir="ltr" chapter="Les 3 types d'apprentissage automatique" domain="biology">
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
              kicker="Données d'entraînement"
              title="Features et labels : la structure des données"
              align="center"
              delay={4}
              size={TEXT_SIZES.subtitle}
            />

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.m }}>
              <DataTable
                width={640}
                delay={100}
                columns={[
                  { label: "Taille", kind: "feature" },
                  { label: "Poids", kind: "feature" },
                  { label: "Classe", kind: "label" },
                ]}
                rows={[
                  { cells: ["92", "133", "Chat"], reveal: 140 },
                  { cells: ["105", "170", "Chien"], reveal: 170 },
                  { cells: ["87", "135", "Chat"], reveal: 200 },
                  { cells: ["103", "155", "Chien"], reveal: 230 },
                  { cells: ["107", "150", "Chien"], reveal: 260 },
                ]}
                newRow={{ cells: ["105", "140", "?"], reveal: 560 }}
              />

              <SmartArrow direction="right" length={110} color={COLORS.brand.primary} delay={400} thickness={3} />

              {/* Modèle puis prédiction */}
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                <div
                  style={{
                    width: 420,
                    padding: "22px 26px",
                    background: COLORS.panel.fill,
                    border: `1.5px solid ${COLORS.panel.border}`,
                    borderRadius: RADIUS.l,
                    opacity: modelT,
                    transform: `translateY(${(1 - modelT) * 20}px)`,
                  }}
                >
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 700,
                      fontSize: 19,
                      letterSpacing: "0.12em",
                      textTransform: "uppercase",
                      color: COLORS.orange.o30,
                    }}
                  >
                    Modèle
                  </div>
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 500,
                      fontSize: 26,
                      color: COLORS.text.secondary,
                      lineHeight: 1.35,
                      marginTop: 6,
                    }}
                  >
                    apprend la relation entre les features et le label
                  </div>
                </div>

                <SmartArrow direction="down" length={64} color={COLORS.brand.primary} delay={600} thickness={3} />

                <div
                  style={{
                    width: 420,
                    padding: "22px 26px",
                    background: COLORS.panel.fill,
                    border: `2px solid ${alpha(COLORS.brand.primary, 0.85)}`,
                    borderRadius: RADIUS.l,
                    opacity: predT,
                    transform: `translateY(${(1 - predT) * 20}px)`,
                  }}
                >
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 700,
                      fontSize: 19,
                      letterSpacing: "0.12em",
                      textTransform: "uppercase",
                      color: COLORS.brand.primary,
                    }}
                  >
                    Prédiction
                  </div>
                  <div
                    style={{
                      fontFamily: FONTS.heading,
                      fontWeight: 800,
                      fontSize: TEXT_SIZES.subtitle - 2,
                      color: COLORS.text.primary,
                      marginTop: 4,
                    }}
                  >
                    Chien
                  </div>
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 500,
                      fontSize: 22,
                      color: COLORS.text.muted,
                      marginTop: 2,
                    }}
                  >
                    pour taille 105 · poids 140
                  </div>
                </div>
              </div>
            </div>

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.l, marginTop: SPACING.xs }}>
              <div style={{ opacity: expo(frame, 700, 20) }}>
                <FormulaCard
                  formula={<>Features (X) → Modèle → Label (y)</>}
                  caption="L'entraînement relie les features à la cible"
                  domain="genetics"
                  delay={700}
                />
              </div>
              <div
                style={{
                  display: "flex",
                  flexDirection: "column",
                  gap: 4,
                  padding: "16px 24px",
                  borderRadius: RADIUS.m,
                  background: COLORS.bg.raised,
                  border: `1.5px solid ${COLORS.panel.border}`,
                  opacity: expo(frame, 795, 24),
                  maxWidth: 520,
                }}
              >
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 700,
                    fontSize: 21,
                    color: COLORS.orange.o60,
                  }}
                >
                  En régression
                </span>
                <span
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 500,
                    fontSize: 24,
                    color: COLORS.text.secondary,
                    lineHeight: 1.35,
                  }}
                >
                  le label devient un nombre continu : un prix en euros
                </span>
              </div>
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S05_DIAGRAM_META = {
  id: "S05-diagram",
  durationInFrames: 1185,
  component: S05Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Données d'entraînement : Features et Labels — diagram (39.5 ث)",
};
