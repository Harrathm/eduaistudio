import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, FONTS, TEXT_SIZES, domainColor} from "../theme";

/**
 * KineticText — نص حركي كلمة-بكلمة متزامن مع التعليق الصوتي (كاريوكي).
 * مصدر التوقيت: voice/sync.json الذي يولده محرك الصوت (Unit 3) —
 * يمرر words: [{w, start, end}] بثوانٍ مطلقة داخل المشهد.
 * الاستعمال الأمثل: التعاريف والمصطلحات الجديدة التي يجب أن «تُسمع وتُرى».
 * v3.8 anti-slop: التظليل بالتسطير المسطّح أو التعبئة — القيمة القديمة
 * "glow" تقبل للتوافق الرجعي لكنها تؤدي إلى تسطير مسطّح (لا هالة نصية).
 */
export const KineticText: React.FC<{
  /** كلمات مع أزمنة البداية/النهاية بالثواني داخل المشهد — من sync.json */
  words: { w: string; start: number; end: number }[];
  /** ثوانٍ الإزاحة إن بدأ المقطع الصوتي متأخراً داخل المشهد */
  audioOffset?: number;
  size?: number;
  domain?: string;
  highlightStyle?: "underline" | "filled" | "glow";
  align?: "center" | "right";
}> = ({
  words,
  audioOffset = 0,
  size = TEXT_SIZES.subtitle,
  domain = "biology",
  highlightStyle = "underline",
  align = "center",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain);
  const t = frame / fps - audioOffset; // الزمن الصوتي الحالي بالثواني

  return (
    <div
      style={{
        display: "flex",
        flexWrap: "wrap",
        direction: "rtl",
        justifyContent: align === "center" ? "center" : "flex-end",
        gap: "0 18px",
        maxWidth: 1400,
        fontFamily: FONTS.heading,
        fontWeight: 800,
        fontSize: size,
        lineHeight: 1.6,
      }}
    >
      {words.map((word, i) => {
        const spoken = t >= word.start;
        const active = t >= word.start && t < word.end + 0.08;

        // حالة الكلمة: لم تُقل (خافتة) / تُقال الآن (مظللة) / انتهت (ثابتة)
        const opacity = spoken ? 1 : 0.28;

        // v3.8: تسطير مسطّح أو تعبئة — لا هالة نصية ولا spring لكل كلمة
        // (أداء أسرع أيضاً: لا استدعاء spring لكل كلمة×إطار)
        const highlight: React.CSSProperties = active
          ? highlightStyle === "filled"
            ? {
                background: accent,
                color: COLORS.text.onBrand,
                padding: "2px 14px",
                borderRadius: 12,
              }
            : {
                borderBottom: `5px solid ${accent}`,
                paddingBottom: 4,
              }
          : {};

        return (
          <span
            key={i}
            style={{
              color: COLORS.text.primary,
              opacity, // إطار-بإطار حتمي — لا CSS transition (قاعدة حتمية Remotion)
              display: "inline-block",
              ...highlight,
            }}
          >
            {word.w}
          </span>
        );
      })}
    </div>
  );
};
