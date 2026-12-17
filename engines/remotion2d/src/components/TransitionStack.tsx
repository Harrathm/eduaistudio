import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR} from "../theme";

/**
 * TransitionStack — طبقة انتقال بين مشهدين تُركّب فوق نهاية المشهد الحالي.
 * أربعة انتقالات معتمدة بالهوية: fade / slide (RTL) / zoom / wipe.
 * v3.8 anti-slop: الانتقال "glow" (وميض هالة) محظور — يقبل للتوافق
 * الرجعي لكنه يؤدي إلى fondu بسيط.
 * الاستعمال: غلّف آخر ~DUR.long إطاراً من المشهد بهذه الطبقة.
 */
export type TransitionKind = "fade" | "slide" | "zoom" | "wipe" | "glow";

export const TRANSITION_DURATION = DUR.long; // 44 إطاراً ≈ 1.5 ث

export const TransitionStack: React.FC<{
  kind?: TransitionKind;
  direction?: "out" | "in";
  color?: string;
  /** durée en images — défaut TRANSITION_DURATION ; raccourcir pour une sortie serrée */
  duration?: number;
}> = ({ kind = "fade", direction = "out", color = COLORS.bg.deep, duration = TRANSITION_DURATION }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  // t: 0 → 1 عبر مدة الانتقال. « in » : début de scène (frames 0→duration).
  // « out » : FIN de scène — fenêtre [total-duration, total] relative à la
  // durée locale (globale en plein écran, locale dans un <Sequence> de fin :
  // les deux usages restent compatibles). Sans ce décalage, un voile « out »
  // en plein écran devient opaque dès la frame `duration` et masque toute
  // la scène (bug corrigé le 15/12, leçon creation-cours-en-ligne S02–S19).
  const t =
    direction === "out"
      ? interpolate(frame, [Math.max(0, durationInFrames - duration), durationInFrames], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : interpolate(frame, [0, duration], [0, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
  const p = direction === "out" ? t : 1 - t;

  const common: React.CSSProperties = {
    position: "absolute",
    inset: 0,
    pointerEvents: "none",
  };

  if (kind === "fade") {
    return <div style={{ ...common, background: color, opacity: p }} />;
  }

  if (kind === "slide") {
    // RTL: اللوحة تدخل من اليمين وتخرج يساراً
    return (
      <div
        style={{
          ...common,
          background: color,
          transform: `translateX(${direction === "out" ? p * 100 : (1 - p) * 100}%)`,
          transformOrigin: "right",
        }}
      />
    );
  }

  if (kind === "zoom") {
    return (
      <div
        style={{
          ...common,
          background: color,
          transform: `scale(${1 + p * 1.6})`,
          opacity: Math.min(1, p * 1.8),
          borderRadius: `${p * 50}%`,
        }}
      />
    );
  }

  if (kind === "wipe") {
    // مسح قطري من الزاوية اليمنى العليا (RTL)
    return (
      <div
        style={{
          ...common,
          background: color,
          clipPath: `polygon(100% 0, 100% 0, ${100 - p * 140}% ${p * 60}%, ${100 - p * 120}% 100%, 0 100%, 0 ${100 - p * 80}%, ${60 - p * 60}% 0)`,
        }}
      />
    );
  }

  // v3.8 anti-slop: القيمة القديمة "glow" = fondu بسيط (الوميض محظور)
  return <div style={{ ...common, background: color, opacity: p * 0.92 }} />;
};

/**
 * ترقية أزمنة الانتقال: يعاد ترتيب إطارات دخول العناصر بعد الانتقال
 * (تُضاف TRASNITION_DURATION إلى كل delay في المشهد التالي).
 */
export const afterTransition = (delayFrames: number): number =>
  delayFrames + Math.round(TRANSITION_DURATION / 2);
