import React from "react";
import { staticFile } from "remotion";
import {COLORS, FONTS, RADIUS, SPACING, TEXT_SIZES} from "../theme";

/**
 * EndCard — الخاتمة (v3.8 anti-slop): شعار القناة الرسمي (PNG) موضوعاً
 * بثبات — بلا نبض ولا توهج ولا ظل —، اسم الدرس، ودعوة للاشتراك في
 * pastille مسطحة Orange 100 نقية (design v2: بلا تدرج وبلا ظل ولا إطار).
 * ملف الشعار: assets/brand/logo-white.png — النسخة الرسمية البيضاء
 * (v3.0.1: ملفات العلامة كلها PNG رسمية من القناة، لا رسم برمجي).
 *
 * v3.8.1 — دعم دروس fr/en (AGENTS.md §7): `dir="ltr"`، و`nextLessonLabel`
 * لتوطين بادئة الدرس القادم، و`footer` لسطر ختامي اختياري.
 */
export const EndCard: React.FC<{
  lessonTitle?: string;
  cta?: string;
  nextLesson?: string;
  /** اتجاه الدرس — rtl (افتراضي) أو ltr للفرنسية/الإنجليزية */
  dir?: "rtl" | "ltr";
  /** بادئة سطر الدرس القادم — الافتراضي «الدرس القادم:» */
  nextLessonLabel?: string;
  /** سطر ختامي صغير (دعوة للمشاركة…) */
  footer?: string;
}> = ({
  lessonTitle,
  cta = "اشترك في EDUAI Learning لتصلك كل الدروس",
  nextLesson,
  dir = "rtl",
  nextLessonLabel = "الدرس القادم:",
  footer,
}) => {
  const isLtr = dir === "ltr";
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: SPACING.l,
        direction: dir,
        textAlign: "center",
      }}
    >
      {/* الشعار — ثابت ومسطح (v3.8: لا نبض ولا توهج) */}
      <img
        src={staticFile("assets/brand/logo-white.png")}
        alt="EDUAI Learning"
        style={{ height: 320, width: "auto" }}
      />

      {lessonTitle ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: TEXT_SIZES.caption + 4,
            color: COLORS.text.secondary,
          }}
        >
          {lessonTitle}
        </div>
      ) : null}

      {/* دعوة الاشتراك — aplat Orange 100 نقية، بلا تدرج ولا ظل (design v2) */}
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: SPACING.m,
          padding: `${SPACING.m}px ${SPACING.xl}px`,
          borderRadius: RADIUS.pill,
          background: COLORS.brand.primary,
        }}
      >
        <span
          style={{
            fontFamily: FONTS.heading,
            fontWeight: 700,
            fontSize: TEXT_SIZES.label - 2,
            color: COLORS.text.onBrand,
          }}
        >
          {cta}
        </span>
      </div>

      {nextLesson ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontSize: TEXT_SIZES.caption - 2,
            color: COLORS.text.muted,
            background: COLORS.panel.fill,
            border: `1.5px solid ${COLORS.panel.border}`,
            borderRadius: RADIUS.pill,
            padding: "8px 24px",
          }}
        >
          {nextLessonLabel} {nextLesson}
        </div>
      ) : null}

      {footer ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 500,
            fontSize: TEXT_SIZES.caption - 4,
            color: COLORS.text.muted,
            opacity: 0.85,
          }}
        >
          {footer}
        </div>
      ) : null}
    </div>
  );
};
