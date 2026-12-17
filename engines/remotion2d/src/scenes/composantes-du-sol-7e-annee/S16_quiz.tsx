import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../../theme";
import { LabShell } from "../../components/LabShell";
import { SpeedBadge } from "../../components/SpeedBadge";

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;

const fadeIn = (frame: number, delay: number) =>
  interpolate(frame - delay, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

const Question: React.FC<{ num: string; text: string; options: string[]; delay: number }> = ({ num, text, options, delay }) => {
  const frame = useCurrentFrame();
  return (
    <div
      style={{
        width: 1580,
        backgroundColor: C.surface.raised,
        border: `2.5px solid ${C.ink}`,
        borderRadius: SCIENCE_LAB.radius.l,
        padding: "26px 38px",
        opacity: fadeIn(frame, delay),
        display: "flex",
        flexDirection: "column",
        gap: 18,
      }}
    >
      <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
        <div style={{ width: 56, height: 56, borderRadius: "50%", backgroundColor: C.ink, color: C.text.onInk, fontFamily: F.display, fontWeight: 700, fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>
          {num}
        </div>
        <div style={{ fontFamily: F.body, fontWeight: 700, fontSize: 40, color: C.ink, lineHeight: 1.45 }}>{text}</div>
      </div>
      <div style={{ display: "flex", flexDirection: "row", gap: 20, paddingRight: 78 }}>
        {options.map((opt, i) => (
          <div key={i} style={{ border: `2px solid ${C.support}`, borderRadius: SCIENCE_LAB.radius.pill, padding: "10px 28px", fontFamily: F.body, fontSize: 34, color: C.text.secondary }}>
            {opt}
          </div>
        ))}
      </div>
    </div>
  );
};

/** S16 — اختبار سريع (استرجاع نشط قبل الملخص؛ الإجابات تُثبَّت في خريطة S17). */
export const S16Quiz: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <LabShell chapter={null} dir="rtl" quiet>
      <div style={{ width: "100%", display: "flex", flexDirection: "column", alignItems: "center" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 28 }}>
          <div style={{ fontFamily: F.display, fontWeight: 700, fontSize: 68, color: C.ink, opacity: fadeIn(frame, 0) }}>اختبر فهمك</div>
          <div style={{ opacity: fadeIn(frame, 30) }}>
            <SpeedBadge label="أوقف الفيديو وفكّر" delay={30} />
          </div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 26, marginTop: 36 }}>
          <Question num="١" text="خدوش واضحة على صفيحتين زجاجيّتين… ما المكوّن المكشوف؟" options={["الرّمل", "الدّبال"]} delay={60} />
          <Question num="٢" text="تربة حبيباتها صغيرة متراصّة… ما صفة نفاذيّتها واستباقيّتها؟" options={["ضعيفة / عالية", "عالية / ضعيفة"]} delay={270} />
          <Question num="٣" text="ما الكاشف الذي يدلّ على وجود الدّبال؟" options={["دخان أسود", "فقاعات هوائيّة"]} delay={480} />
        </div>
      </div>
    </LabShell>
  );
};

export const S16_QUIZ_META = {
  id: "composantes-du-sol-s16-quiz",
  durationInFrames: 675,
  component: S16Quiz as unknown as React.FC<Record<string, unknown>>,
  description: "اختبار سريع — quiz (22.5 ث)",
};
