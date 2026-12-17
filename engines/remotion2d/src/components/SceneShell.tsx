import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, FONTS, RADIUS, SPACING, alpha, domainColor} from "../theme";

/**
 * SceneShell — الحاوية الأساسية لكل مشهد (v3.8 anti-slop):
 * خلفية كحلية عميقة إلى تماماً (لا توهجات قطرية ولا vignette)، شبكة
 * مختبرية خفيفة، شارة الفصل أعلى اليمين بلوحة معتمة بلا هالة، شعار
 * القناة الرسمي مصغراً أعلى اليسار (logo-watermark.png — ملف رسمي من
 * القناة، شفافية 60٪، ≤6٪ من ارتفاع الشاشة — charte 2026)، وشريط تقدم
 * سفلي بلون Orange 100 الصريح.
 * العمق يأتي من تسلسل الأسطح (Navy 100 → 85 → 65) والحدود — أبداً من تأثير.
 * استعمله دائماً كأبعد طبقة في أي مشهد.
 *
 * v3.8.1 — `dir` يتبع لغة الدرس (AGENTS.md §7): "rtl" للعربية (افتراضي) و"ltr"
 * للفرنسية/الإنجليزية. في LTR تُنقل الشارة إلى اليسار والشعار المصغّر إلى اليمين.
 * `texture` يستقبل نسيجاً اختيارياً (HexLattice…) يُرسم فوق الخلفية وتحت المحتوى.
 */
export const SceneShell: React.FC<{
  children: React.ReactNode;
  /** اسم الفصل لعرضه في الشارة العلوية — null يعني بلا شارة */
  chapter?: string | null;
  /** نطاق المفهوم لتلوين الشارة والشريط */
  domain?: string;
  showProgress?: boolean;
  /** تقليل عناصر الخلفية للمشاهد المركزة (مخططات) */
  quiet?: boolean;
  /** إخفاء الشعار المصغر (مشاهد الخاتمة التي تعرض الشعار كبيراً) */
  showLogo?: boolean;
  /** اتجاه الدرس: rtl (عربي، افتراضي) أو ltr (فرنسي/إنجليزي) */
  dir?: "rtl" | "ltr";
  /** نسيج خلفية اختياري (HexLattice، dnaHelix…) يُرسم فوق الخلفية وتحت المحتوى */
  texture?: React.ReactNode;
}> = ({ children, chapter = null, domain, showProgress = true, quiet = false, showLogo = true, dir = "rtl", texture }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, height } = useVideoConfig();
  const progress = durationInFrames > 1 ? frame / (durationInFrames - 1) : 0;
  const accent = domainColor(domain);
  const logoH = Math.min(Math.round(height * 0.055), 60);
  const isLtr = dir === "ltr";

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.bg.deep,
        direction: dir,
        fontFamily: FONTS.body,
        color: COLORS.text.primary,
      }}
    >
      {/* شبكة مختبرية — نسيج الخلفية الوحيد المسموح (مع الشبكة السداسية في الجينيريك) */}
      <svg
        width="100%"
        height="100%"
        style={{ position: "absolute", inset: 0, opacity: quiet ? 0.35 : 0.7 }}
      >
        <defs>
          <pattern id="eduai-grid" width="64" height="64" patternUnits="userSpaceOnUse">
            <path d="M 64 0 L 0 0 0 64" fill="none" stroke={COLORS.bg.grid} strokeWidth="1" />
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill="url(#eduai-grid)" />
      </svg>

      {/* نسيج اختياري (hexLattice / dnaHelix / circuit) — فوق الخلفية وتحت المحتوى */}
      {texture ? (
        <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }} aria-hidden>
          {texture}
        </div>
      ) : null}

      {/* شارة الفصل أعلى اليمين — لوحة معتمة بلا هالة (v3.8) */}
      {chapter ? (
        <div
          style={{
            position: "absolute",
            top: SPACING.m,
            ...(isLtr ? { left: SPACING.xl } : { right: SPACING.xl }),
            display: "flex",
            alignItems: "center",
            gap: SPACING.s,
            padding: `${SPACING.xs + 2}px ${SPACING.m}px`,
            borderRadius: RADIUS.pill,
            background: COLORS.panel.fill,
            border: `1.5px solid ${COLORS.panel.border}`,
            fontSize: 26,
            fontFamily: FONTS.body,
            color: COLORS.text.secondary,
          }}
        >
          <span
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              backgroundColor: accent,
            }}
          />
          {chapter}
        </div>
      ) : null}

      {/* شعار القناة الرسمي مصغراً أعلى اليسار — charte 2026 */}
      {showLogo ? (
        <Img
          src={staticFile("assets/brand/logo-watermark.png")}
          alt="EDUAI"
          style={{
            position: "absolute",
            top: SPACING.m,
            ...(isLtr ? { right: SPACING.xl } : { left: SPACING.xl }),
            height: logoH,
            width: "auto",
            opacity: 0.6,
            zIndex: 30,
          }}
        />
      ) : null}

      {/* منطقة المحتوى — هوامش آمنة */}
      <AbsoluteFill
        style={{
          padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl + 24}px`,
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        {children}
      </AbsoluteFill>

      {/* شريط التقدم السفلي — يمتلئ من اليمين لليسار، Orange 100 صريح (v3.8) */}
      {showProgress ? (
        <div
          style={{
            position: "absolute",
            bottom: 0,
            right: 0,
            left: 0,
            height: 6,
            background: alpha(COLORS.text.onBrand, 0.08),
          }}
        >
          <div
            style={{
              height: "100%",
              width: `${progress * 100}%`,
              background: COLORS.brand.primary,
            }}
          />
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
