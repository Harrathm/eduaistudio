import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

const CARDS = [
  "تمييز مكوّنات التّربة الخمسة",
  "شرح مصدر كلّ مكوّن",
  "استعمال الكاشف المناسب للكشف عنه",
  "تفسير سلوك الماء داخل التّربة",
];

/** S02 — بطاقة الأهداف (بنية lesson-full). */
export const S02Objectives: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter="الأهداف" dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 72, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          ماذا ستفهم بعد هذا الدّرس؟
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 36, marginTop: 70 }}>
          {CARDS.map((text, i) => (
            <div
              key={i}
              style={{
                width: 380,
                minHeight: 300,
                backgroundColor: C.surface.raised,
                border: `2px solid ${C.ink}`,
                borderRadius: SCIENCE_LAB.radius.l,
                padding: 36,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 24,
                opacity: fadeIn(frame, 30 + i * 100),
              }}
            >
              <div
                style={{
                  width: 72,
                  height: 72,
                  borderRadius: "50%",
                  backgroundColor: C.ink,
                  color: C.text.onInk,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: F.display,
                  fontWeight: 700,
                  fontSize: 38,
                }}
              >
                {["١", "٢", "٣", "٤"][i]}
              </div>
              <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 38, color: C.ink, textAlign: "center", lineHeight: 1.45 }}>
                {text}
              </div>
            </div>
          ))}
        </div>
      </div>
    </LabShell>
  );
};

export const S02_OBJECTIVES_META = {
  id: "composantes-du-sol-s02-objectives",
  durationInFrames: 495,
  component: S02Objectives as unknown as React.FC<Record<string, unknown>>,
  description: "بطاقة الأهداف — objectives (16.5 ث)",
};
