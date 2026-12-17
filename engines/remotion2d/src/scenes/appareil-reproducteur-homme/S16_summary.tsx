import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS } from "../../theme";

/**
 * S16 — Synthèse : cinq repères (summary fr, LTR, 37 s / 1110 images).
 *
 * Lecture visuelle (storyboard) : carte de synthèse — cinq panneaux navy
 * clair à filet orange disposés autour d'un pictogramme central de
 * testicule. 1 « Albuginée → lobules → tubules séminifères », 2 « Double
 * fonction : Sertoli / Leydig », 3 « Scrotum ≈ 35 °C », 4 « Épididyme →
 * déférent → éjaculateur → urètre », 5 « 3 glandes annexes = sperme ».
 * Titres crème 38, détails crème 30 ; chiffres clés (35 °C, ≈ 40 cm, 2–5 mL)
 * en orange. Titre écran : « Structure → fonction : cinq repères à retenir ».
 * Aucun badge de chapitre (scène « بدون فصل »).
 *
 * Mouvement : les cinq blocs apparaissent un par un (stagger 8 images,
 * ease-out-expo, synchronisés sur les cuts de la voix) ; le trajet du bloc 4
 * se surligne deux fois ; arrêt net de 2 s sur la carte complète avant la
 * coupe ; aucun halo. Transitions : fade/fade.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const ORANGE = COLORS.brand.primary;
const ORANGE60 = COLORS.orange.o60;

const BEATS = {
  b1: 60,
  b2: 270,
  b3: 510,
  b4: 720,
  b5: 900,
  traj1: 810, // première surbrillance du trajet (bloc 4)
  traj2: 960, // seconde surbrillance
  exitFade: 8,
} as const;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

const pulse = (frame: number, at: number) => fadeIn(frame, at, 6) * (1 - fadeIn(frame, at + 20, 6));

type Panel = {
  n: number;
  at: number;
  title: React.ReactNode;
  detail: React.ReactNode;
  style: React.CSSProperties;
};

export const S16Summary: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const titleT = fadeIn(frame, 0, 12);
  const medallionT = fadeIn(frame, 20, 14);
  const trajBoost = Math.max(pulse(frame, BEATS.traj1), pulse(frame, BEATS.traj2));

  const panelT = (at: number) => fadeIn(frame, at, 12);

  const panels: Panel[] = [
    {
      n: 1,
      at: BEATS.b1,
      title: (
        <>
          Albuginée <span style={{ color: ORANGE60 }}>→</span> lobules <span style={{ color: ORANGE60 }}>→</span>{" "}
          tubules séminifères
        </>
      ),
      detail: "pelotonnés à l'intérieur du testicule",
      style: { left: 0, top: 0, width: 660 },
    },
    {
      n: 2,
      at: BEATS.b2,
      title: "Double fonction : Sertoli / Leydig",
      detail: "exocrine par les tubules · endocrine par les cellules de Leydig",
      style: { right: 0, top: 0, width: 660 },
    },
    {
      n: 3,
      at: BEATS.b3,
      title: (
        <>
          Scrotum ≈ <span style={{ color: ORANGE }}>35 °C</span>
        </>
      ),
      detail: "la spermatogenèse exige cette fraîcheur",
      style: { left: 0, top: 300, width: 580 },
    },
    {
      n: 4,
      at: BEATS.b4,
      title: "Les voies spermatiques",
      detail: (
        <>
          Épididyme{" "}
          <span style={{ color: trajBoost > 0.4 ? ORANGE : ORANGE60 }}>→</span> déférent{" "}
          <span style={{ color: trajBoost > 0.4 ? ORANGE : ORANGE60 }}>→</span> éjaculateur{" "}
          <span style={{ color: trajBoost > 0.4 ? ORANGE : ORANGE60 }}>→</span> urètre ·{" "}
          <span style={{ color: ORANGE }}>≈ 40 cm</span>
        </>
      ),
      style: { right: 0, top: 300, width: 580 },
    },
    {
      n: 5,
      at: BEATS.b5,
      title: (
        <>
          <span style={{ color: ORANGE }}>3</span> glandes annexes = sperme
        </>
      ),
      detail: (
        <>
          vésicules · prostate · Cowper — <span style={{ color: ORANGE }}>2–5 mL</span> par éjaculat
        </>
      ),
      style: { left: 456, top: 560, width: 880 },
    },
  ];

  return (
    <AbsoluteFill>
      <SceneShell domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            padding: "92px 64px 28px",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
          }}
        >
          <div
            style={{
              fontFamily: FONTS.heading,
              fontSize: 44,
              fontWeight: 700,
              color: CREAM,
              textAlign: "center",
              marginBottom: 26,
              opacity: titleT,
              transform: `translateY(${(1 - titleT) * 16}px)`,
            }}
          >
            Structure <span style={{ color: ORANGE }}>→</span> fonction : cinq repères à retenir
          </div>

          <div style={{ position: "relative", width: 1792, height: 780 }}>
            {/* Médaillon central : pictogramme testicule */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: 390,
                transform: `translate(-50%, -50%) scale(${0.92 + 0.08 * medallionT})`,
                width: 300,
                height: 300,
                borderRadius: "50%",
                background: COLORS.bg.surface,
                border: `3px solid ${ORANGE}`,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                gap: 10,
                opacity: medallionT,
              }}
            >
              <Icon name="testis" size={150} color={CREAM} delay={24} />
              <div style={{ fontFamily: FONTS.heading, fontSize: 30, fontWeight: 700, color: ORANGE60 }}>5 repères</div>
            </div>

            {/* Les cinq panneaux */}
            {panels.map((p) => {
              const t = panelT(p.at);
              return (
                <div
                  key={p.n}
                  style={{
                    position: "absolute",
                    ...p.style,
                    background: COLORS.panel.fill,
                    border: `2px solid ${ORANGE}`,
                    borderRadius: 18,
                    padding: "24px 30px",
                    opacity: t,
                    transform: `translateY(${(1 - t) * 22}px)`,
                  }}
                >
                  <div style={{ display: "flex", alignItems: "flex-start", gap: 18 }}>
                    <span
                      style={{
                        width: 52,
                        height: 52,
                        borderRadius: "50%",
                        background: ORANGE,
                        color: DEEP,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                        fontFamily: FONTS.heading,
                        fontSize: 27,
                        fontWeight: 800,
                        flexShrink: 0,
                      }}
                    >
                      {p.n}
                    </span>
                    <div>
                      <div style={{ fontFamily: FONTS.heading, fontSize: 38, fontWeight: 700, color: CREAM, lineHeight: 1.2 }}>
                        {p.title}
                      </div>
                      <div style={{ fontFamily: FONTS.body, fontSize: 30, color: COLORS.text.secondary, lineHeight: 1.35, marginTop: 8 }}>
                        {p.detail}
                      </div>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={BEATS.exitFade} />
      <Sequence from={durationInFrames - BEATS.exitFade} durationInFrames={BEATS.exitFade} layout="none" name="Sortie — fondu">
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S16_SUMMARY_META = {
  id: "appareil-reproducteur-homme-s16-summary",
  durationInFrames: 1110,
  component: S16Summary as unknown as React.FC<Record<string, unknown>>,
  description: "Synthèse : cinq repères — summary (37,0 s)",
};
