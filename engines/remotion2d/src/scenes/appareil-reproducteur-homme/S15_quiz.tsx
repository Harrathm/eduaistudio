import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { Icon } from "../../components/Icon";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, FONTS, TEXT_SIZES } from "../../theme";

/**
 * S15 — Question éclair : qui produit la testostérone ? (quiz fr, LTR, 26 s / 780 images).
 *
 * Lecture visuelle (storyboard) : carte opaque centrée sur navy. Question en
 * Playfair 56 crème : « Quelle structure produit la testostérone ? ». Trois
 * options en panneaux navy clair numérotés 1, 2, 3 : tubules séminifères /
 * cellules de Sertoli / cellules de Leydig. Un anneau orange se vide pendant
 * 3 s. L'option 3 s'entoure d'un cadre orange et passe en surbrillance ; les
 * autres s'estompent. En bas, rappel crème : « Tubules → spermatozoïdes.
 * Leydig → testostérone. »
 *
 * Mouvement : question en 10 images, options en stagger 6 images, anneau de
 * compte à rebours 3 s, révélation par cadre (type Circumscribe) en 12
 * images, rappel à 20 s ; aucun effet élastique. Transitions : pop in / fade out.
 *
 * Déviation documentée : QuizCard (ressort élastique, correction verte,
 * lettres A/B/C, aucun anneau de compte à rebours, question en 42 px) ne
 * couvre pas la spécification — mise en œuvre sur mesure avec SceneShell,
 * Icon et TransitionStack de la bibliothèque.
 */

const CREAM = COLORS.neutral.creme;
const DEEP = COLORS.bg.deep;
const SURFACE = COLORS.bg.surface;
const ORANGE = COLORS.brand.primary;

const BEATS = {
  cardIn: 12,
  questionIn: 10,
  optsAt: 150, // 5 s — options en stagger 6 images
  ringAt: 390, // 13 s — « prends trois secondes »
  ringDur: 90, // 3 s
  revealAt: 510, // 17 s — cadre orange en 12 images
  revealDur: 12,
  reminderAt: 600, // 20 s
  exitFade: 8,
} as const;

const OPTIONS = ["tubules séminifères", "cellules de Sertoli", "cellules de Leydig"] as const;
const CORRECT = 2;

const fadeIn = (frame: number, at: number, dur: number) =>
  interpolate(frame, [at, at + dur], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

export const S15Quiz: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const cardT = fadeIn(frame, 0, BEATS.cardIn);
  const qT = fadeIn(frame, 0, BEATS.questionIn);
  const ringT = fadeIn(frame, BEATS.ringAt - 60, 14) * (1 - fadeIn(frame, BEATS.revealAt, 10));
  const ringProgress = interpolate(frame, [BEATS.ringAt, BEATS.ringAt + BEATS.ringDur], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const revealT = fadeIn(frame, BEATS.revealAt, BEATS.revealDur);
  const reminderT = fadeIn(frame, BEATS.reminderAt, 14);

  const optT = (i: number) => fadeIn(frame, BEATS.optsAt + i * 6, 12);
  const optOpacity = (i: number) => optT(i) * (i === CORRECT ? 1 : 1 - 0.55 * revealT);
  const optBorder = (i: number) =>
    i === CORRECT
      ? `${2 + 3 * revealT}px solid ${ORANGE}`
      : `1.5px solid ${COLORS.panel.border}`;

  return (
    <AbsoluteFill>
      <SceneShell domain="biology" dir="ltr">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
          {/* Carte opaque centrée */}
          <div
            style={{
              width: 1300,
              background: COLORS.panel.fill,
              border: `2px solid ${CREAM}`,
              borderRadius: 24,
              padding: "40px 56px 44px",
              opacity: cardT,
              transform: `scale(${0.96 + 0.04 * cardT})`,
            }}
          >
            {/* Rangée supérieure : chip + anneau de compte à rebours */}
            <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 26 }}>
              <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
                <span
                  style={{
                    background: ORANGE,
                    color: DEEP,
                    fontFamily: FONTS.body,
                    fontSize: TEXT_SIZES.chip,
                    fontWeight: 800,
                    borderRadius: 999,
                    padding: "8px 24px",
                  }}
                >
                  Question éclair
                </span>
                <Icon name="hormone" size={44} color={ORANGE} delay={6} />
              </div>

              {/* Anneau orange qui se vide en 3 s */}
              <svg width="84" height="84" viewBox="0 0 84 84" style={{ opacity: ringT }}>
                <circle cx={42} cy={42} r={34} fill="none" stroke={COLORS.panel.border} strokeWidth={7} />
                <circle
                  cx={42}
                  cy={42}
                  r={34}
                  fill="none"
                  stroke={ORANGE}
                  strokeWidth={7}
                  strokeLinecap="round"
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * ringProgress}
                  transform="rotate(-90 42 42)"
                />
                <text
                  x={42}
                  y={52}
                  textAnchor="middle"
                  fontFamily={FONTS.heading}
                  fontSize={28}
                  fontWeight={700}
                  fill={CREAM}
                >
                  {Math.max(0, Math.ceil(3 * (1 - ringProgress)))}
                </text>
              </svg>
            </div>

            {/* Question (Playfair 56 crème) */}
            <div
              style={{
                fontFamily: FONTS.heading,
                fontSize: 56,
                fontWeight: 700,
                color: CREAM,
                textAlign: "center",
                lineHeight: 1.2,
                marginBottom: 36,
                opacity: qT,
                transform: `translateY(${(1 - qT) * 16}px)`,
              }}
            >
              Quelle structure produit la testostérone ?
            </div>

            {/* Options numérotées */}
            <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
              {OPTIONS.map((opt, i) => (
                <div
                  key={opt}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: 22,
                    background: i === CORRECT && revealT > 0 ? SURFACE : COLORS.bg.deep,
                    border: optBorder(i),
                    borderRadius: 16,
                    padding: "20px 28px",
                    opacity: optOpacity(i),
                    transform: `translateX(${(1 - optT(i)) * -36}px) ${i === CORRECT ? `scale(${1 + 0.02 * revealT})` : ""}`,
                  }}
                >
                  <span
                    style={{
                      width: 56,
                      height: 56,
                      borderRadius: "50%",
                      background: i === CORRECT && revealT > 0 ? ORANGE : SURFACE,
                      border: `2px solid ${i === CORRECT && revealT > 0 ? ORANGE : CREAM}`,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      fontFamily: FONTS.heading,
                      fontSize: 28,
                      fontWeight: 700,
                      color: i === CORRECT && revealT > 0 ? DEEP : CREAM,
                      flexShrink: 0,
                    }}
                  >
                    {i + 1}
                  </span>
                  <span
                    style={{
                      fontFamily: FONTS.body,
                      fontSize: 38,
                      fontWeight: i === CORRECT && revealT > 0 ? 700 : 500,
                      color: CREAM,
                    }}
                  >
                    {opt}
                  </span>
                  {i === CORRECT ? (
                    <span style={{ marginLeft: "auto", opacity: revealT }}>
                      <Icon name="check-circle" size={44} color={ORANGE} delay={BEATS.revealAt + 4} />
                    </span>
                  ) : null}
                </div>
              ))}
            </div>
          </div>

          {/* Rappel (20 s) */}
          <div
            style={{
              marginTop: 34,
              fontFamily: FONTS.heading,
              fontSize: 36,
              fontWeight: 700,
              color: CREAM,
              textAlign: "center",
              opacity: reminderT,
              transform: `translateY(${(1 - reminderT) * 16}px)`,
            }}
          >
            Tubules <span style={{ color: ORANGE }}>→</span> spermatozoïdes · Leydig{" "}
            <span style={{ color: ORANGE }}>→</span> testostérone
          </div>
        </div>
      </SceneShell>

      <TransitionStack kind="zoom" direction="in" duration={10} />
      <Sequence from={durationInFrames - BEATS.exitFade} durationInFrames={BEATS.exitFade} layout="none" name="Sortie — fondu">
        <TransitionStack kind="fade" direction="out" duration={BEATS.exitFade} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S15_QUIZ_META = {
  id: "appareil-reproducteur-homme-s15-quiz",
  durationInFrames: 780,
  component: S15Quiz as unknown as React.FC<Record<string, unknown>>,
  description: "Question éclair : qui produit la testostérone ? — quiz (26,0 s)",
};
