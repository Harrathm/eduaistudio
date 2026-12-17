import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha } from "../../theme";
import { Chip, Fade, Headline, expo } from "./kit";

type Objective = { n: string; text: string; reveal: number };

const OBJECTIVES: Objective[] = [
  { n: "01", text: "Distinguer supervisé, non-supervisé et renforcement", reveal: 50 },
  { n: "02", text: "Expliquer la classification : chien contre chat", reveal: 205 },
  { n: "03", text: "Expliquer la régression : le prix d'une maison selon sa surface", reveal: 345 },
  {
    n: "04",
    text: "Identifier les composants de la boucle agent-environnement",
    reveal: 490,
  },
  { n: "05", text: "Interpréter une frontière de décision et des clusters", reveal: 770 },
];

const LOOP_PARTS = ["agent", "environnement", "état", "action", "récompense"];

/**
 * S03 — Objectifs de la leçon.
 *
 * Cinq objectifs numérotés typographiquement (01—05, jamais en pastille),
 * révélés un par un ; l'objectif 4 (boucle agent-environnement) est mis en
 * évidence et ses cinq composants s'affichent en cinq chips. Aucun « épisode ».
 * Direction LTR.
 */
export const S03Objectives: React.FC = () => {
  const frame = useCurrentFrame();

  return (
    <SceneShell dir="ltr">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "flex-start",
              gap: SPACING.m,
              width: 1420,
              direction: "ltr",
            }}
          >
            <Headline kicker="Objectifs de la leçon" title="Ce que vous allez comprendre" delay={4} />

            <div style={{ display: "flex", flexDirection: "column", width: "100%", marginTop: SPACING.s }}>
              {OBJECTIVES.map((o) => {
                const t = expo(frame, o.reveal, 20);
                const isFocus = o.n === "04";
                const focusT = expo(frame, 620, 24);
                return (
                  <div
                    key={o.n}
                    style={{
                      position: "relative",
                      display: "flex",
                      alignItems: "center",
                      gap: 22,
                      padding: "16px 20px",
                      borderTop: `1px solid ${alpha(COLORS.text.primary, 0.09)}`,
                      opacity: t,
                      transform: `translateX(${(1 - t) * -22}px)`,
                    }}
                  >
                    {isFocus ? (
                      <div
                        style={{
                          position: "absolute",
                          inset: 0,
                          background: alpha(COLORS.brand.primary, 0.09),
                          borderLeft: `4px solid ${alpha(COLORS.brand.primary, 0.9)}`,
                          borderRadius: RADIUS.s,
                          opacity: focusT,
                        }}
                      />
                    ) : null}
                    <div
                      style={{
                        position: "relative",
                        fontFamily: FONTS.heading,
                        fontWeight: 800,
                        fontSize: 30,
                        color: isFocus ? COLORS.brand.primary : COLORS.orange.o60,
                        width: 54,
                        fontVariantNumeric: "tabular-nums",
                      }}
                    >
                      {o.n}
                    </div>
                    <div
                      style={{
                        position: "relative",
                        fontFamily: FONTS.body,
                        fontWeight: isFocus ? 600 : 500,
                        fontSize: 33,
                        color: COLORS.text.primary,
                        lineHeight: 1.35,
                      }}
                    >
                      {o.text}
                    </div>
                  </div>
                );
              })}
            </div>

            {/* Les cinq composants de la boucle — n'apparaissent qu'avec l'objectif 4 */}
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: SPACING.s,
                marginLeft: 76,
                minHeight: 62,
              }}
            >
              {LOOP_PARTS.map((p, i) => (
                <Chip key={p} label={p} delay={628 + i * 6} accent={COLORS.brand.primary} />
              ))}
            </div>

            <div style={{ display: "flex", alignItems: "center", gap: SPACING.m, marginTop: SPACING.xs }}>
              <Chip
                label="À la fin : poser la bonne question à vos données"
                delay={960}
                accent={COLORS.orange.o60}
                size={28}
              />
              <Chip label="exemples corrigés · sans étiquette · par essais" delay={978} size={24} />
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S03_OBJECTIVES_META = {
  id: "S03-objectives",
  durationInFrames: 1095,
  component: S03Objectives as unknown as React.FC<Record<string, unknown>>,
  description: "Objectifs de la leçon — objectives (36.5 ث)",
};
