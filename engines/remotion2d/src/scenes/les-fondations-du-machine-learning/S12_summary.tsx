import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Fade, Headline, RLLoop, expo } from "./kit";

type Column = {
  icon: string;
  title: string;
  term: string;
  rows: { label: string; value: string }[];
  loop?: boolean;
};

const COLUMNS: Column[] = [
  {
    icon: "graduation-cap",
    title: "Supervisé",
    term: "Apprentissage supervisé",
    rows: [
      { label: "Entrée", value: "features + labels" },
      { label: "Sortie", value: "une classe ou un prix" },
      { label: "Usage", value: "prédire" },
    ],
  },
  {
    icon: "microscope",
    title: "Non-supervisé",
    term: "Apprentissage non supervisé",
    rows: [
      { label: "Entrée", value: "features seules" },
      { label: "Sortie", value: "des clusters" },
      { label: "Usage", value: "explorer" },
    ],
  },
  {
    icon: "target",
    title: "Renforcement",
    term: "Apprentissage par renforcement",
    rows: [
      { label: "Entrée", value: "état" },
      { label: "Sortie", value: "action" },
      { label: "Usage", value: "décider par essais" },
    ],
    loop: true,
  },
];

/**
 * S12 — Synthèse : carte récapitulative des trois types.
 *
 * Trois colonnes (Entrée / Sortie / Usage) révélées en stagger 10, la colonne
 * Renforcement portant le pictogramme Agent ↔ Environnement avec « récompense »
 * sur le retour. Bandeau final : « 3 portes, 1 objectif : apprendre des
 * régularités ». Aucun « épisode ».
 */
export const S12Summary: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <SceneShell dir="ltr">
      <Fade outFrames={14}>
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
              kicker="Synthèse"
              title="Trois portes, un même cœur"
              align="center"
              delay={4}
              size={TEXT_SIZES.subtitle}
            />

            <div style={{ display: "flex", alignItems: "stretch", gap: SPACING.m }}>
              {COLUMNS.map((c, ci) => {
                const t = expo(frame, 40 + ci * 10, 26);
                return (
                  <div
                    key={c.title}
                    style={{
                      width: 500,
                      display: "flex",
                      flexDirection: "column",
                      gap: 12,
                      padding: "20px 24px",
                      background: COLORS.panel.fill,
                      border: `1.5px solid ${alpha(COLORS.brand.primary, ci === 2 ? 0.85 : 0.45)}`,
                      borderRadius: RADIUS.l,
                      opacity: t,
                      transform: `translateY(${(1 - t) * 24}px)`,
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
                      <Icon name={c.icon} size={38} color={COLORS.orange.o60} delay={46 + ci * 10} />
                      <div style={{ display: "flex", flexDirection: "column", lineHeight: 1.1 }}>
                        <span
                          style={{
                            fontFamily: FONTS.heading,
                            fontWeight: 800,
                            fontSize: 32,
                            color: COLORS.text.primary,
                          }}
                        >
                          {c.title}
                        </span>
                        <span style={{ fontFamily: FONTS.body, fontSize: 18, color: COLORS.text.muted }}>{c.term}</span>
                      </div>
                    </div>

                    <div style={{ height: 1, background: alpha(COLORS.text.primary, 0.1) }} />

                    {c.rows.map((r, ri) => {
                      const rt = expo(frame, 120 + ci * 10 + ri * 8, 20);
                      return (
                        <div
                          key={r.label}
                          style={{
                            display: "flex",
                            flexDirection: "column",
                            gap: 2,
                            opacity: rt,
                            transform: `translateX(${(1 - rt) * -14}px)`,
                          }}
                        >
                          <span
                            style={{
                              fontFamily: FONTS.body,
                              fontWeight: 700,
                              fontSize: 18,
                              letterSpacing: "0.12em",
                              textTransform: "uppercase",
                              color: COLORS.orange.o30,
                            }}
                          >
                            {r.label}
                          </span>
                          <span
                            style={{
                              fontFamily: FONTS.body,
                              fontWeight: 600,
                              fontSize: 28,
                              color: COLORS.text.primary,
                            }}
                          >
                            {r.value}
                          </span>
                        </div>
                      );
                    })}

                    {c.loop ? (
                      <div style={{ marginTop: "auto", paddingTop: SPACING.s }}>
                        <RLLoop width={452} height={132} delay={420} />
                      </div>
                    ) : null}
                  </div>
                );
              })}
            </div>

            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.s,
                padding: `${SPACING.s}px ${SPACING.xl}px`,
                borderRadius: RADIUS.pill,
                background: COLORS.bg.raised,
                border: `1.5px solid ${COLORS.panel.border}`,
                fontFamily: FONTS.heading,
                fontWeight: 700,
                fontSize: 30,
                color: COLORS.text.primary,
                opacity: expo(frame, 800, 26),
              }}
            >
              3 portes, 1 objectif : apprendre des régularités
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S12_SUMMARY_META = {
  id: "S12-summary",
  durationInFrames: 1110,
  component: S12Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse : carte récapitulative des 3 types — summary (37.0 ث)",
};
