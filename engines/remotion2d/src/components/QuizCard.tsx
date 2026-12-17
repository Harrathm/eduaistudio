import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SPRING, STAGGER, TEXT_SIZES} from "../theme";

const LETTERS = ["أ", "ب", "ج", "د"];

/**
 * QuizCard — سؤال تقييمي مصغر: يظهر السؤال، ثم الخيارات تباعاً،
 * وعند revealAt يتوهج الخيار الصحيح ويخفت الباقي. متوافق RTL بالكامل.
 *
 * v3.8.1 — دعم دروس fr/en (AGENTS.md §7): `dir="ltr"` يقلب اتجاه الصفوف
 * وحركة الدخول وعلامة السؤال، و`letters` يتيح A/B/C، و`explanation`
 * يُظهر تفسيراً قصيراً بعد الكشف.
 */
export const QuizCard: React.FC<{
  question: string;
  options: string[];
  /** فهرس الخيار الصحيح (0-based) */
  correctIndex: number;
  /** الإطار الذي يُكشف فيه الجواب —null يعني بلا كشف */
  revealAt?: number | null;
  delay?: number;
  /** اتجاه الدرس — rtl (افتراضي) أو ltr للفرنسية/الإنجليزية */
  dir?: "rtl" | "ltr";
  /** حروف الخيارات — الافتراضي أ/ب/ج/د، ولـ LTR مرّر A/B/C */
  letters?: string[];
  /** تفسير مختصر يظهر بعد الكشف */
  explanation?: string;
}> = ({
  question,
  options,
  correctIndex,
  revealAt = null,
  delay = 0,
  dir = "rtl",
  letters = LETTERS,
  explanation,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const isLtr = dir === "ltr";

  const qIn = spring({ frame: frame - delay, fps, config: SPRING });
  const revealed = revealAt === null ? false : frame >= revealAt;
  const explainIn = spring({ frame: frame - (revealAt ?? 0) - DUR.short, fps, config: SPRING });

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "stretch",
        gap: 22,
        direction: dir,
        width: 1150,
        maxWidth: "92%",
      }}
    >
      {/* السؤال */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: 18,
          opacity: Math.min(1, Math.max(qIn, 0) * 1.4),
          transform: `translateY(${(1 - Math.max(qIn, 0)) * 22}px)`,
        }}
      >
        <div
          style={{
            width: 64,
            height: 64,
            borderRadius: RADIUS.m,
            background: COLORS.brand.primary,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontFamily: FONTS.heading,
            fontWeight: 800,
            fontSize: 34,
            color: COLORS.text.onBrand,
            flexShrink: 0,
          }}
        >
          {isLtr ? "?" : "؟"}
        </div>
        <h3
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 700,
            fontSize: TEXT_SIZES.subtitle - 2,
            color: COLORS.text.primary,
            margin: 0,
            lineHeight: 1.35,
            textAlign: isLtr ? "left" : "right",
          }}
        >
          {question}
        </h3>
      </div>

      {/* الخيارات */}
      <div style={{ display: "flex", flexDirection: "column", gap: 14 }}>
        {options.map((opt, i) => {
          const optIn = spring({
            frame: frame - delay - DUR.short - i * STAGGER,
            fps,
            config: SPRING,
          });
          const isCorrect = revealed && i === correctIndex;
          const isDimmed = revealed && i !== correctIndex;
          const borderColor = isCorrect
            ? COLORS.state.success
            : i === correctIndex
              ? `${COLORS.state.success}30`
              : PANEL.border;
          return (
            <div
              key={i}
              style={{
                display: "flex",
                alignItems: "center",
                gap: 18,
                padding: `16px 22px`,
                background: isCorrect ? `${COLORS.state.success}14` : PANEL.background,
                border: `1.5px solid ${borderColor}`,
                borderRadius: RADIUS.m,
                opacity:
                  Math.min(1, Math.max(optIn, 0) * 1.4) * (isDimmed ? interpolate(frame - (revealAt ?? 0), [0, 20], [1, 0.35], { extrapolateRight: "clamp" }) : 1),
                transform: `translateX(${(1 - Math.max(optIn, 0)) * (isLtr ? -40 : 40)}px)`,
              }}
            >
              <span
                style={{
                  width: 46,
                  height: 46,
                  borderRadius: "50%",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  fontFamily: FONTS.heading,
                  fontWeight: 700,
                  fontSize: 24,
                  color: isCorrect ? COLORS.text.onBrand : COLORS.text.secondary,
                  background: isCorrect ? COLORS.state.success : COLORS.bg.raised,
                  border: `1.5px solid ${isCorrect ? COLORS.state.success : COLORS.panel.border}`,
                  flexShrink: 0,
                }}
              >
                {letters[i] ?? i + 1}
              </span>
              <span
                style={{
                  fontFamily: FONTS.body,
                  fontWeight: 500,
                  fontSize: TEXT_SIZES.caption + 2,
                  color: COLORS.text.primary,
                  textAlign: isLtr ? "left" : "right",
                }}
              >
                {opt}
              </span>
              {isCorrect ? (
                <Icon
                  name="check-circle"
                  size={36}
                  color={COLORS.state.success}
                  delay={(revealAt ?? 0) + 4}
                  style={isLtr ? { marginLeft: "auto" } : { marginRight: "auto" }}
                />
              ) : null}
            </div>
          );
        })}
      </div>

      {/* التفسير — يظهر بعد الكشف فقط */}
      {explanation && revealed ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: TEXT_SIZES.caption,
            color: COLORS.text.secondary,
            background: `${COLORS.state.success}10`,
            border: `1.5px solid ${COLORS.state.success}44`,
            borderRadius: RADIUS.m,
            padding: "12px 24px",
            textAlign: isLtr ? "left" : "right",
            opacity: Math.min(1, Math.max(explainIn, 0) * 1.4),
            transform: `translateY(${(1 - Math.max(explainIn, 0)) * 12}px)`,
          }}
        >
          {explanation}
        </div>
      ) : null}
    </div>
  );
};
