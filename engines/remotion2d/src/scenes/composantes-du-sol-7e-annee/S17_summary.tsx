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

const inRange = (frame: number, a: number, b: number) => frame >= a && frame < b;

const Branch: React.FC<{ title: string; lines: string[]; delay: number; active: boolean }> = ({ title, lines, delay, active }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        width: 640,
        backgroundColor: C.surface.raised,
        border: `3px solid ${active ? C.accent : C.ink}`,
        borderRadius: SCIENCE_LAB.radius.l,
        padding: "24px 32px",
        opacity: fadeIn(frame, delay),
      }}
    >
      <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 42, color: active ? C.accent : C.ink, textAlign: "center" }}>{title}</div>
      {lines.map((l, i) => (
        <div key={i} style={{ fontFamily: F.body, fontSize: 34, color: C.text.secondary, textAlign: "center", marginTop: 10, lineHeight: 1.5 }}>
          {l}
        </div>
      ))}
    </div>
  );
};

/** S17 — خريطة الملخص (F01+F16+F12): أربعة مكونات وكاشفاتها والصيغتان. */
export const S17Summary: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter={null} dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 66, color: C.ink, textAlign: "center", opacity: fadeIn(frame, 0) }}>
          ماذا نحفظ من هذا الدّرس؟
        </div>
        <div
          style={{
            marginTop: 26,
            backgroundColor: C.ink,
            color: C.text.onInk,
            borderRadius: SCIENCE_LAB.radius.pill,
            padding: "14px 54px",
            fontFamily: F.display,
            fontWeight: 700,
            fontSize: 46,
            opacity: fadeIn(frame, 40),
          }}
        >
          التّربة مزيج مكوّنات
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 40, marginTop: 30 }}>
          <Branch title="موادّ معدنيّة صلبة" lines={["الرّمل: خدوش الصّفيحتين", "الطّين: عجينة لدنة"]} delay={120} active={inRange(frame, 120, 320)} />
          <Branch title="موادّ عضويّة" lines={["الدّبال: دخان أسود عند الحرق"]} delay={330} active={inRange(frame, 330, 530)} />
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 40, marginTop: 28 }}>
          <Branch title="ماء وأملاح ذائبة" lines={["الماء: بخار عند التّسخين", "الأملاح: فوران مع الحمض"]} delay={540} active={inRange(frame, 540, 700)} />
          <Branch title="هواء" lines={["الفقاعات الصّاعدة في الماء"]} delay={640} active={inRange(frame, 640, 795)} />
        </div>
        <div style={{ display: "flex", flexDirection: "row", gap: 22, marginTop: 30, opacity: fadeIn(frame, 700) }}>
          <div style={{ border: `2.5px solid ${C.ink}`, borderRadius: SCIENCE_LAB.radius.m, backgroundColor: C.surface.raised, padding: "12px 28px", fontFamily: F.body, fontWeight: 700, fontSize: 34, color: C.ink }}>
            النّفاذيّة = المسكوب ÷ الزّمن
          </div>
          <div style={{ border: `2.5px solid ${C.ink}`, borderRadius: SCIENCE_LAB.radius.m, backgroundColor: C.surface.raised, padding: "12px 28px", fontFamily: F.body, fontWeight: 700, fontSize: 34, color: C.ink }}>
            الاستباقيّة = المسكوب − النّافذ
          </div>
        </div>
      </div>
    </LabShell>
  );
};

export const S17_SUMMARY_META = {
  id: "composantes-du-sol-s17-summary",
  durationInFrames: 795,
  component: S17Summary as unknown as React.FC<Record<string, unknown>>,
  description: "خريطة الملخص — summary (26.5 ث)",
};
