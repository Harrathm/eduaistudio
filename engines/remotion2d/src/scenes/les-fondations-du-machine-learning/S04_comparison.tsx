import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { LowerThird } from "../../components/LowerThird";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Fade, Headline, expo } from "./kit";

type Paradigm = {
  icon: string;
  title: string;
  term: string;
  input: string;
  example: string;
  /** fenêtre d'activation pendant la voix off */
  from: number;
  to: number;
};

const PARADIGMS: Paradigm[] = [
  {
    icon: "graduation-cap",
    title: "Supervisé",
    term: "Apprentissage supervisé",
    input: "Données étiquetées (X, y)",
    example: "Chien / Chat",
    from: 40,
    to: 340,
  },
  {
    icon: "microscope",
    title: "Non-supervisé",
    term: "Apprentissage non-supervisé",
    input: "Features seules (X)",
    example: "Groupes d'objets proches",
    from: 340,
    to: 670,
  },
  {
    icon: "target",
    title: "Renforcement",
    term: "Apprentissage par renforcement",
    input: "Agent + Environnement",
    example: "Action → Récompense",
    from: 670,
    to: 960,
  },
];

/**
 * S04 — Comparaison des 3 paradigmes.
 *
 * Trois colonnes égales, révélées en stagger 15 ; la colonne active pendant la
 * voix off reçoit un filet Orange 100 (aucun halo, aucune lueur), puis les trois
 * restent allumées. Bandeau de synthèse en fin de plan.
 */
export const S04Comparison: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <SceneShell dir="ltr" chapter="Les 3 types d'apprentissage automatique" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.l,
              width: 1600,
              direction: "ltr",
            }}
          >
            <Headline
              kicker="Comparaison"
              title="Trois paradigmes, trois sources d'information"
              align="center"
              delay={4}
              size={TEXT_SIZES.subtitle + 2}
            />

            <div style={{ display: "flex", alignItems: "stretch", gap: SPACING.m, width: "100%" }}>
              {PARADIGMS.map((p, i) => {
                const t = expo(frame, 40 + i * 15, 24);
                const isActive = frame >= p.from && frame < p.to;
                const allOn = frame >= 960;
                const lit = isActive || allOn;
                return (
                  <div
                    key={p.title}
                    style={{
                      flex: 1,
                      display: "flex",
                      flexDirection: "column",
                      alignItems: "flex-start",
                      gap: 14,
                      padding: "26px 28px",
                      borderRadius: RADIUS.l,
                      background: COLORS.panel.fill,
                      border: `1.5px solid ${alpha(lit ? COLORS.brand.primary : COLORS.panel.border, lit ? 0.85 : 1)}`,
                      opacity: t,
                      transform: `translateY(${(1 - t) * 26}px)`,
                    }}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                      <Icon name={p.icon} size={44} color={lit ? COLORS.brand.primary : COLORS.orange.o60} delay={46 + i * 15} />
                      <div style={{ display: "flex", flexDirection: "column", lineHeight: 1.15 }}>
                        <span
                          style={{
                            fontFamily: FONTS.heading,
                            fontWeight: 800,
                            fontSize: TEXT_SIZES.label - 6,
                            color: COLORS.text.primary,
                          }}
                        >
                          {p.title}
                        </span>
                        <span
                          style={{
                            fontFamily: FONTS.body,
                            fontSize: 19,
                            color: COLORS.text.muted,
                          }}
                        >
                          {p.term}
                        </span>
                      </div>
                    </div>

                    <div style={{ height: 1, width: "100%", background: alpha(COLORS.text.primary, 0.1) }} />

                    <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
                      <span
                        style={{
                          fontFamily: FONTS.body,
                          fontWeight: 700,
                          fontSize: 19,
                          letterSpacing: "0.12em",
                          textTransform: "uppercase",
                          color: COLORS.orange.o30,
                        }}
                      >
                        Entrée
                      </span>
                      <span
                        style={{
                          fontFamily: FONTS.body,
                          fontWeight: 600,
                          fontSize: 29,
                          color: COLORS.text.primary,
                          lineHeight: 1.3,
                        }}
                      >
                        {p.input}
                      </span>
                    </div>

                    <div style={{ display: "flex", flexDirection: "column", gap: 6 }}>
                      <span
                        style={{
                          fontFamily: FONTS.body,
                          fontWeight: 700,
                          fontSize: 19,
                          letterSpacing: "0.12em",
                          textTransform: "uppercase",
                          color: COLORS.orange.o30,
                        }}
                      >
                        Exemple
                      </span>
                      <span
                        style={{
                          fontFamily: FONTS.body,
                          fontWeight: 500,
                          fontSize: 27,
                          color: COLORS.text.secondary,
                          lineHeight: 1.35,
                        }}
                      >
                        {p.example}
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Bandeau de synthèse — la règle qui départage les trois */}
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.l,
                padding: `${SPACING.s}px ${SPACING.l}px`,
                background: COLORS.panel.fill,
                border: `1.5px solid ${COLORS.panel.border}`,
                borderRadius: RADIUS.pill,
                opacity: expo(frame, 960, 24),
              }}
            >
              {[
                "Avec des étiquettes → prédire",
                "Sans étiquettes → découvrir",
                "Avec des récompenses → essais et erreurs",
              ].map((line, i) => (
                <span
                  key={line}
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 600,
                    fontSize: 25,
                    color: i === 1 ? COLORS.text.primary : COLORS.text.secondary,
                    opacity: expo(frame, 966 + i * 6, 20),
                  }}
                >
                  {line}
                </span>
              ))}
            </div>
          </div>
        </AbsoluteFill>

        <LowerThird
          title="Trois paradigmes, un même objectif"
          subtitle="généraliser à partir d'exemples"
          icon="layers"
          domain="biology"
          side="left"
          delay={1000}
        />
      </Fade>
    </SceneShell>
  );
};

export const S04_COMPARISON_META = {
  id: "S04-comparison",
  durationInFrames: 1065,
  component: S04Comparison as unknown as React.FC<Record<string, unknown>>,
  description: "Comparaison des 3 paradigmes — comparison (35.5 ث)",
};
