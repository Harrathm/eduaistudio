import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { CounterStat } from "../../components/CounterStat";
import { COLORS, FONTS, SPACING, TEXT_SIZES, domainColor } from "../../theme";
import { Card, Chip, Fade, Headline } from "./kit";

/**
 * S24 — مثال عملي محسوب (16 ث / 480 إطاراً): عينية ثابتة ×10 —
 * شيئية ×4 ← ×40، ×10 ← ×100، ×40 ← ×400 (F02). Trois compteurs séquentiels.
 */
export const S24Formula: React.FC = () => {
  const accent = domainColor("biology");
  const cases = [
    { obj: "شيئية صغرى", mult: "×4", total: 40, expr: "10 × 4 = 40", delay: 60 },
    { obj: "شيئية متوسطة", mult: "×10", total: 100, expr: "10 × 10 = 100", delay: 210 },
    { obj: "شيئية كبيرة", mult: "×40", total: 400, expr: "10 × 40 = 400", delay: 360 },
  ];

  return (
    <SceneShell chapter="قوة التكبير والتوثيق" domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="مثال عملي: العينية بعشرة أمثال" kicker="مثال عملي محسوب" align="center" delay={2} size={TEXT_SIZES.title - 10} />

            <Chip label="العدسة العينية ثابتة" term="×10" icon="eye" delay={30} accent={accent} filled />

            <div style={{ display: "flex", gap: SPACING.l, direction: "rtl" }}>
              {cases.map((c) => (
                <Card key={c.obj} delay={c.delay} accent={accent} style={{ width: 460 }} pad={SPACING.l}>
                  <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
                    <Chip label={c.obj} term={c.mult} delay={c.delay + 6} accent={COLORS.orange.o30} size={TEXT_SIZES.chip - 2} />
                    <CounterStat to={c.total} prefix="×" label="قوة التكبير الكلي" domain="biology" delay={c.delay + 18} countFrames={60} />
                    <div
                      style={{
                        fontFamily: FONTS.body,
                        fontWeight: 700,
                        fontSize: 30,
                        color: COLORS.orange.o30,
                        direction: "ltr",
                        fontVariantNumeric: "tabular-nums",
                      }}
                    >
                      {c.expr}
                    </div>
                  </div>
                </Card>
              ))}
            </div>

            <div style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: 26, color: COLORS.text.muted }}>
              كل حالة تُحسب وتُسجَّل في حينها
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S24_FORMULA_META = {
  id: "utilisation-microscope-s24-formula",
  durationInFrames: 480,
  component: S24Formula as unknown as React.FC<Record<string, unknown>>,
  description: "Exemple calculé : oculaire ×10 avec objectifs ×4/×10/×40 → ×40/×100/×400 — formula (16 s)",
};
