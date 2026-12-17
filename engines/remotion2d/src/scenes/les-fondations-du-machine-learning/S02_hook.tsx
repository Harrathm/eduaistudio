import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { Icon } from "../../components/Icon";
import { CounterStat } from "../../components/CounterStat";
import { SmartArrow } from "../../components/SmartArrow";
import { COLORS, FONTS, PANEL, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Beat, Card, Chip, Fade, expo } from "./kit";

/** Carte-icône du hook : pictogramme + libellé d'usage concret */
const UseCaseCard: React.FC<{ icon: string; label: string; delay: number }> = ({ icon, label, delay }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, 20);
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 16,
        width: 280,
        padding: "28px 20px",
        background: PANEL.background,
        border: `1.5px solid ${COLORS.panel.border}`,
        borderRadius: RADIUS.l,
        opacity: t,
        transform: `translateY(${(1 - t) * 26}px)`,
      }}
    >
      <Icon name={icon} size={72} color={COLORS.orange.o60} delay={delay + 4} />
      <div
        style={{
          fontFamily: FONTS.body,
          fontWeight: 600,
          fontSize: TEXT_SIZES.chip,
          color: COLORS.text.secondary,
          textAlign: "center",
          lineHeight: 1.3,
        }}
      >
        {label}
      </div>
    </div>
  );
};

/**
 * S02 — Hook : une machine peut-elle apprendre seule ?
 *
 * Visuel : question Playfair centrée, trois usages en cascade (assistant,
 * voiture autonome, jeu de dames), bandeau réponse « Machine Learning », puis
 * le repère historique vérifié Arthur Samuel 1959 (F08) et la bascule
 * « règles → régularités ». Aucun halo, ease-out-expo, stagger 6.
 */
export const S02Hook: React.FC = () => {
  return (
    <SceneShell dir="ltr" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.m,
              width: "100%",
              direction: "ltr",
            }}
          >
            <AnimatedTitle
              title="Une machine peut-elle apprendre seule ?"
              align="center"
              delay={6}
              size={TEXT_SIZES.subtitle + 6}
            />

            <div style={{ position: "relative", width: "100%", height: 540, marginTop: SPACING.m }}>
              {/* 0-8 s : trois usages concrets */}
              <Beat from={0} to={240}>
                <div style={{ display: "flex", alignItems: "center", gap: SPACING.l }}>
                  <UseCaseCard icon="brain" label="Un assistant qui répond" delay={20} />
                  <UseCaseCard icon="zap" label="Une voiture qui freine seule" delay={26} />
                  <UseCaseCard icon="play" label="Un programme qui joue aux dames" delay={32} />
                </div>
              </Beat>

              {/* 8-12 s : la réponse en deux mots */}
              <Beat from={240} to={372}>
                <Card delay={244} accent={alpha(COLORS.brand.primary, 0.7)} pad={SPACING.l}>
                  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 }}>
                    <div
                      style={{
                        fontFamily: FONTS.body,
                        fontWeight: 600,
                        fontSize: TEXT_SIZES.caption,
                        color: COLORS.text.secondary,
                        letterSpacing: "0.04em",
                      }}
                    >
                      La réponse tient en deux mots
                    </div>
                    <div
                      style={{
                        fontFamily: FONTS.heading,
                        fontWeight: 800,
                        fontSize: TEXT_SIZES.hero * 0.82,
                        color: COLORS.text.primary,
                        lineHeight: 1.05,
                      }}
                    >
                      Machine Learning
                    </div>
                    <div
                      style={{
                        fontFamily: FONTS.body,
                        fontWeight: 500,
                        fontSize: TEXT_SIZES.caption,
                        color: COLORS.orange.o60,
                      }}
                    >
                      Apprentissage automatique
                    </div>
                  </div>
                </Card>
              </Beat>

              {/* 12-18 s : le repère historique vérifié */}
              <Beat from={372} to={545}>
                <Card delay={376} pad={SPACING.l}>
                  <div style={{ display: "flex", alignItems: "center", gap: SPACING.xl }}>
                    <CounterStat
                      to={1959}
                      from={1959}
                      groupThousands={false}
                      label="Arthur Samuel — jeu de dames"
                      domain="genetics"
                      countFrames={24}
                      delay={380}
                    />
                    <div
                      style={{
                        width: 2,
                        height: 150,
                        background: alpha(COLORS.text.primary, 0.12),
                      }}
                    />
                    <div
                      style={{
                        fontFamily: FONTS.body,
                        fontWeight: 500,
                        fontSize: TEXT_SIZES.caption,
                        color: COLORS.text.secondary,
                        maxWidth: 460,
                        lineHeight: 1.5,
                        textAlign: "left",
                      }}
                    >
                      Un programme apprend déjà à jouer au jeu de dames : le premier jalon du
                      machine learning.
                    </div>
                  </div>
                </Card>
              </Beat>

              {/* 18-24 s : des règles aux régularités */}
              <Beat from={545} to={742}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l }}>
                  <div
                    style={{
                      fontFamily: FONTS.heading,
                      fontWeight: 700,
                      fontSize: TEXT_SIZES.subtitle - 2,
                      color: COLORS.text.primary,
                    }}
                  >
                    Elle ne suit plus des règles : elle tire des régularités
                  </div>
                  <div style={{ display: "flex", alignItems: "center", gap: SPACING.m }}>
                    <Chip label="Exemples" delay={570} />
                    <SmartArrow direction="right" length={180} color={COLORS.brand.primary} delay={578} />
                    <Chip label="Régularités" delay={590} accent={COLORS.brand.primary} filled />
                    <SmartArrow direction="right" length={180} color={COLORS.brand.primary} delay={600} />
                    <Chip label="Prédiction" delay={612} />
                  </div>
                </div>
              </Beat>

              {/* 24-31 s : la feuille de route de la vidéo */}
              <Beat from={742} to={930}>
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m }}>
                  <div
                    style={{
                      fontFamily: FONTS.body,
                      fontWeight: 600,
                      fontSize: TEXT_SIZES.caption,
                      color: COLORS.text.secondary,
                    }}
                  >
                    Dans cette vidéo, vous posez les fondations
                  </div>
                  <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
                    <Chip label="3 grandes familles" delay={760} icon="layers" />
                    <Chip label="Classification" delay={772} icon="target" />
                    <Chip label="Régression" delay={784} icon="activity" />
                  </div>
                </div>
              </Beat>
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S02_HOOK_META = {
  id: "S02-hook",
  durationInFrames: 930,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Hook : une machine peut-elle apprendre seule ? — hook (31.0 ث)",
};
