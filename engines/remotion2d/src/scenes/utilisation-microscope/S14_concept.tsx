import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { ChapterCard } from "../../components/ChapterCard";
import { COLORS, FONTS, RADIUS, SPACING, STAGGER } from "../../theme";
import { Fade, expo } from "./kit";

/**
 * S14 — فاصل الفصل الثالث (6.5 ث / 195 إطاراً): ChapterCard رقم 03
 * «خطوات المشاهدة» + خمس نقاط مرقمة (1–5) تمهيداً لسلسلة الخطوات.
 */
export const S14Concept: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneShell chapter="خطوات المشاهدة" domain="biology">
      <Fade outFrames={12}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl, direction: "rtl" }}>
            <ChapterCard
              number="03"
              title="خطوات المشاهدة"
              subtitle="الفصل الثالث: خمس خطوات بالترتيب"
              icon="target"
              domain="biology"
            />
            <div style={{ display: "flex", gap: SPACING.m, direction: "ltr" }}>
              {[1, 2, 3, 4, 5].map((n) => {
                const t = expo(frame, 60 + (n - 1) * STAGGER * 5, 14);
                return (
                  <span
                    key={n}
                    style={{
                      width: 62,
                      height: 62,
                      borderRadius: "50%",
                      background: COLORS.panel.fill,
                      border: `2px solid ${COLORS.brand.primary}`,
                      color: COLORS.orange.o30,
                      fontFamily: FONTS.heading,
                      fontWeight: 800,
                      fontSize: 30,
                      display: "flex",
                      alignItems: "center",
                      justifyContent: "center",
                      opacity: t,
                      transform: `scale(${0.6 + 0.4 * t})`,
                      direction: "ltr",
                    }}
                  >
                    {n}
                  </span>
                );
              })}
            </div>
            <div style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: 24, color: COLORS.text.muted, opacity: expo(frame, 165, 16) }}>
              لا يجوز قلب ترتيبها
            </div>
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S14_CONCEPT_META = {
  id: "utilisation-microscope-s14-concept",
  durationInFrames: 195,
  component: S14Concept as unknown as React.FC<Record<string, unknown>>,
  description: "Intercalaire chapitre 03 : خمس خطوات بالترتيب — concept (6,5 s)",
};
