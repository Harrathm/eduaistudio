import React from "react";
import { COLORS, FONTS, SPACING, TEXT_SIZES } from "../theme";

/**
 * ChapterRail — rail de progression persistant en tête de scène : un segment
 * par chapitre, remplissage du segment courant selon la progression dans la
 * scène. Primitive motion v3.9 (statique par frame, pilotée par les props).
 * À monter dans les scènes de contenu (pas le générique ni l'outro finale).
 */
export const ChapterRail: React.FC<{
  chapters: string[];
  /** index du chapitre courant (0-based) */
  current: number;
  /** progression dans le chapitre courant (0..1) */
  progress?: number;
  dir?: "ltr" | "rtl";
  showLabel?: boolean;
  style?: React.CSSProperties;
}> = ({ chapters, current, progress = 0, dir = "ltr", showLabel = false, style }) => {
  const clamped = Math.max(0, Math.min(1, progress));
  return (
    <div
      style={{
        position: "absolute",
        top: 0,
        left: 0,
        right: 0,
        padding: `${SPACING.m}px ${SPACING.xl}px 0`,
        fontFamily: FONTS.body,
        pointerEvents: "none",
        ...style,
      }}
    >
      <div
        style={{
          display: "flex",
          flexDirection: dir === "rtl" ? "row-reverse" : "row",
          gap: SPACING.s,
        }}
      >
        {chapters.map((label, i) => {
          const fill = i < current ? 1 : i === current ? clamped : 0;
          return (
            <div
              key={label}
              style={{
                flex: 1,
                height: 6,
                borderRadius: 3,
                background: COLORS.panel.border,
                overflow: "hidden",
              }}
            >
              <div
                style={{
                  width: `${fill * 100}%`,
                  height: "100%",
                  background: COLORS.brand.primary,
                  borderRadius: 3,
                }}
              />
            </div>
          );
        })}
      </div>
      {showLabel && chapters[current] ? (
        <div
          style={{
            marginTop: SPACING.xs,
            textAlign: dir === "rtl" ? "right" : "left",
            color: COLORS.text.secondary,
            fontSize: TEXT_SIZES.caption,
            fontWeight: 600,
          }}
        >
          {chapters[current]}
        </div>
      ) : null}
    </div>
  );
};
