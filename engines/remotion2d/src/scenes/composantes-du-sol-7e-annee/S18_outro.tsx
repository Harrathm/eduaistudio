import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame } from "remotion";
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

/** S18 — الخاتمة والدعوة للاشتراك (EndCard Science Lab: شعار أسود رسمي + CTA حبر واحد). */
export const S18Outro: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter={null} dir="rtl" quiet showProgress={false}>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <Img
          src={staticFile("assets/brand/logo-black.png")}
          alt="EDUAI Learning"
          style={{ height: 150, width: "auto", opacity: fadeIn(frame, 0) }}
        />
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 62, color: C.ink, textAlign: "center", marginTop: 36, opacity: fadeIn(frame, 24) }}>
          فككنا مزيج التّربة عنصرًا عنصرًا
        </div>
        <div
          style={{
            marginTop: 34,
            backgroundColor: C.ink,
            color: C.text.onInk,
            borderRadius: SCIENCE_LAB.radius.pill,
            padding: "18px 58px",
            fontFamily: F.body,
            fontWeight: 700,
            fontSize: 40,
            opacity: fadeIn(frame, 70),
          }}
        >
          اشترك في EDUAI Learning
        </div>
        <div
          style={{
            marginTop: 30,
            backgroundColor: C.surface.raised,
            border: `2px solid ${C.ink}`,
            borderRadius: SCIENCE_LAB.radius.l,
            padding: "20px 40px",
            fontFamily: F.body,
            fontSize: 36,
            color: C.text.secondary,
            textAlign: "center",
            opacity: fadeIn(frame, 120),
          }}
        >
          راجع الكاشفات الستّة والصّيغتين في بطاقة الدّرس المرافقة
        </div>
        <div style={{ fontFamily: F.body, fontSize: 30, color: C.support, textAlign: "center", marginTop: 30, opacity: fadeIn(frame, 180) }}>
          علوم الحياة والأرض — السّنة السّابعة أساسي
        </div>
      </div>
    </LabShell>
  );
};

export const S18_OUTRO_META = {
  id: "composantes-du-sol-s18-outro",
  durationInFrames: 285,
  component: S18Outro as unknown as React.FC<Record<string, unknown>>,
  description: "الخاتمة والدعوة للاشتراك — outro (9.5 ث)",
};
