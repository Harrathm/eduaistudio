import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SHADOW, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * PunnettSquare — échiquier de croisement: جدول التهجين الأحادي — أليلات
 * أبوين على الضلعين، والطرز الوراثية تتكشف خلية خلية، مع تظليل
 * اختياري للنتيجة المطلوبة (مثلاً الطرز المرضي) ومفاتيح النسب.
 * الحروف دائماً LTR حتى داخل درس عربي — رمز وراثي لاتيني.
 */
export const PunnettSquare: React.FC<{
  parentTop: string[];
  parentSide: string[];
  cells?: string[][];
  highlight?: number[];
  caption?: string;
  domain?: string;
  delay?: number;
}> = ({ parentTop, parentSide, cells, highlight = [], caption, domain, delay = 0 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "genetics");

  const cols = parentTop.slice(0, 4);
  const rows = parentSide.slice(0, 4);

  // الطرز: جمع الأليلين مرتبة — الكبيرة أولاً (ترميز الكتاب المدرسي)
  const auto = (a: string, b: string) =>
    [a, b].sort((x, y) => (x === y ? 0 : x === x.toUpperCase() ? -1 : 1)).join("");

  const grid = cells ?? rows.map((r) => cols.map((c) => auto(r, c)));

  const CELL = 150;
  const HEAD = 92;
  const W = HEAD + cols.length * CELL;
  const H = HEAD + rows.length * CELL;

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 34 }}>
      <div style={{ direction: "ltr" }}>
        <div style={{ display: "flex" }}>
          {/* الزاوية الفارغة — رمز التهجين */}
          <div style={{ width: HEAD, height: HEAD, display: "flex", alignItems: "center", justifyContent: "center" }}>
            <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 40, color: alpha(accent, 0.9) }}>×</span>
          </div>
          {/* أليلات الأب العلوي */}
          {cols.map((c, i) => {
            const inS = spring({ frame: frame - delay - i * STAGGER, fps, config: SPRING });
            return (
              <div key={`t${i}`} style={{ width: CELL, height: HEAD, display: "flex", alignItems: "center", justifyContent: "center" }}>
                <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 44, color: COLORS.text.primary, transform: `scale(${Math.max(inS, 0.001)})` }}>
                  {c}
                </span>
              </div>
            );
          })}
        </div>

        {/* الصفوف */}
        {rows.map((r, ri) => (
          <div key={`r${ri}`} style={{ display: "flex" }}>
            <div style={{ width: HEAD, height: CELL, display: "flex", alignItems: "center", justifyContent: "center" }}>
              <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 44, color: COLORS.text.primary, transform: `scale(${Math.max(spring({ frame: frame - delay - (ri + 1) * STAGGER, fps, config: SPRING }), 0.001)})` }}>
                {r}
              </span>
            </div>
            {cols.map((c, ci) => {
              const idx = ri * cols.length + ci;
              const inS = spring({
                frame: frame - delay - DUR.short - idx * STAGGER,
                fps,
                config: { ...SPRING, stiffness: 240, mass: 0.5 },
              });
              const hot = highlight.includes(idx);
              return (
                <div
                  key={`c${idx}`}
                  style={{
                    width: CELL,
                    height: CELL,
                    margin: 5,
                    background: hot ? alpha(accent, 0.3) : PANEL.background,
                    border: `2px solid ${hot ? accent : alpha(accent, 0.4)}`,
                    borderRadius: RADIUS.m,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                    transform: `scale(${Math.max(inS, 0.001)})`,
                  }}
                >
                  <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: 46, color: hot ? accent : COLORS.text.primary }}>
                    {grid[ri]?.[ci] ?? ""}
                  </span>
                </div>
              );
            })}
          </div>
        ))}
      </div>

      {/* النتيجة / النسبة */}
      {caption ? (
        <div
          style={{
            padding: "14px 34px",
            background: PANEL.background,
            border: `1.5px solid ${alpha(accent, 0.55)}`,
            borderRadius: RADIUS.l,
            boxShadow: SHADOW.card,
            opacity: spring({ frame: frame - delay - DUR.medium - (cols.length * rows.length) * STAGGER, fps, config: SPRING }),
          }}
        >
          <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.caption, color: COLORS.text.primary }}>
            {caption}
          </span>
        </div>
      ) : null}
    </div>
  );
};
