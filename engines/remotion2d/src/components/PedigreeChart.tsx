import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, FONTS, PANEL, RADIUS, SHADOW, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * PedigreeChart — الشجرة العائلية (Arbre généalogique): أجيال في صفوف
 * (الجد أعلى)، مربعات للذكور ودوائر للإناث، معبأ = مصاب، منقّط = حامل
 * للصفة. وصلات الزواج أفقية ووصلات النسل من منتصف الزوج إلى أبنائه.
 * النموذج: transmissions héréditaires — أمراض مورثة.
 */
type Person = {
  id: string;
  gen: number;
  sex: "m" | "f";
  affected?: boolean;
  carrier?: boolean;
  label?: string;
};

export const PedigreeChart: React.FC<{
  individuals: Person[];
  unions: { a: string; b: string; children: string[] }[];
  domain?: string;
  delay?: number;
  rtl?: boolean;
}> = ({ individuals, unions, domain, delay = 0, rtl = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "genetics");

  // توزيع المواقع: كل جيل صف، الأفراد موزعون بالتساوي داخل صفهم
  const gens = Array.from(new Set(individuals.map((p) => p.gen))).sort();
  const genRows = gens.map((g) => individuals.filter((p) => p.gen === g));
  const posOf: Record<string, { x: number; y: number }> = {};
  gens.forEach((g, gi) => {
    const row = genRows[gi];
    row.forEach((p, i) => {
      const spanX = Math.min(84, 22 * Math.max(row.length - 1, 1));
      posOf[p.id] = {
        x: row.length === 1 ? 50 : 50 - spanX / 2 + (i / (row.length - 1)) * spanX,
        y: 16 + (gi / Math.max(gens.length - 1, 1)) * 66,
      };
    });
  });
  const px = (id: string) => {
    const p = posOf[id];
    return { x: (p.x / 100) * 1920, y: (p.y / 100) * 1080 };
  };

  // ترتيب ظهور: جيلاً جيلاً
  const stepOf = (id: string) => {
    const g = individuals.find((p) => p.id === id)?.gen ?? 0;
    return gens.indexOf(g);
  };

  const shapeIn = (id: string) =>
    spring({
      frame: frame - delay - stepOf(id) * STAGGER * 2.2,
      fps,
      config: { ...SPRING, stiffness: 230, mass: 0.55 },
    });

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: rtl ? "rtl" : "ltr" }}>
      <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        {/* وصلات الزواج + النسل */}
        {unions.map((u, i) => {
          const A = px(u.a);
          const B = px(u.b);
          const midX = (A.x + B.x) / 2;
          const childDraw = spring({
            frame: frame - delay - (stepOf(u.children[0] ?? u.a) + 1) * STAGGER * 2.2 - 4,
            fps,
            config: SPRING,
          });
          const xs = u.children.map((c) => px(c).x);
          const busX1 = Math.min(...xs, midX);
          const busX2 = Math.max(...xs, midX);
          const childTop = u.children.length
            ? Math.min(...u.children.map((c) => px(c).y))
            : A.y;
          return (
            <React.Fragment key={`u${i}`}>
              <line x1={A.x} y1={A.y} x2={B.x} y2={B.y} stroke={alpha(accent, 0.8)} strokeWidth={2.5} />
              {u.children.length ? (
                <g style={{ opacity: Math.max(childDraw, 0.001) }}>
                  <line x1={midX} y1={A.y} x2={midX} y2={childTop - 70} stroke={alpha(accent, 0.8)} strokeWidth={2.5} />
                  <line x1={busX1} y1={childTop - 70} x2={busX2} y2={childTop - 70} stroke={alpha(accent, 0.8)} strokeWidth={2.5} />
                  {u.children.map((c, ci) => {
                    const C = px(c);
                    const d = spring({
                      frame: frame - delay - (stepOf(c) + 1) * STAGGER * 2.2 - 6 + ci * 2,
                      fps,
                      config: SPRING,
                    });
                    return (
                      <line
                        key={ci}
                        x1={C.x}
                        y1={childTop - 70}
                        x2={C.x}
                        y2={C.y - 34 * d}
                        stroke={alpha(accent, 0.8)}
                        strokeWidth={2.5}
                        style={{ opacity: Math.max(d, 0.001) }}
                      />
                    );
                  })}
                </g>
              ) : null}
            </React.Fragment>
          );
        })}
      </svg>

      {/* الأفراد */}
      {individuals.map((p) => {
        const inS = shapeIn(p.id);
        const P = px(p.id);
        const size = 62;
        const fill = p.affected
          ? alpha(accent, 0.9)
          : p.carrier
            ? alpha(accent, 0.18)
            : PANEL.background;
        return (
          <div
            key={p.id}
            style={{
              position: "absolute",
              left: `${(P.x / 1920) * 100}%`,
              top: `${(P.y / 1080) * 100}%`,
              transform: `translate(-50%, -50%) scale(${Math.max(inS, 0.001)})`,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 5,
            }}
          >
            <div
              style={{
                width: p.sex === "m" ? size : size - 4,
                height: p.sex === "m" ? size : size - 4,
                borderRadius: p.sex === "m" ? RADIUS.s : "50%",
                background: fill,
                border: p.affected
                  ? `3.5px solid ${accent}`
                  : p.carrier
                    ? `2.5px dashed ${alpha(accent, 0.9)}`
                    : `2.5px solid ${alpha(accent, 0.9)}`,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              {p.affected ? (
                <span style={{ fontFamily: FONTS.body, fontWeight: 800, fontSize: 26, color: COLORS.text.onBrand }}>
                  ✓
                </span>
              ) : null}
            </div>
            {p.label ? (
              <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.caption - 6, color: COLORS.text.primary, background: alpha(COLORS.text.primary, 0.04), padding: "2px 8px", borderRadius: RADIUS.s }}>
                {p.label}
              </span>
            ) : null}
          </div>
        );
      })}

      {/* دليل الرموز */}
      <div
        style={{
          position: "absolute",
          bottom: 34,
          right: rtl ? 46 : undefined,
          left: rtl ? undefined : 46,
          display: "flex",
          alignItems: "center",
          gap: 22,
          padding: "12px 20px",
          background: PANEL.background,
          border: PANEL.border,
          borderRadius: RADIUS.m,
          boxShadow: SHADOW.card,
        }}
      >
        <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted }}>الدليل:</span>
        <div style={{ width: 22, height: 22, borderRadius: RADIUS.s, background: alpha(accent, 0.9), border: `2px solid ${alpha(accent, 0.9)}` }} />
        <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.primary }}>مصاب</span>
        <div style={{ width: 20, height: 20, borderRadius: "50%", background: PANEL.background, border: `2px dashed ${alpha(accent, 0.9)}` }} />
        <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.primary }}>حامل</span>
        <div style={{ width: 20, height: 20, borderRadius: "50%", background: PANEL.background, border: `2px solid ${alpha(accent, 0.9)}` }} />
        <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.primary }}>سليم</span>
      </div>
    </div>
  );
};
