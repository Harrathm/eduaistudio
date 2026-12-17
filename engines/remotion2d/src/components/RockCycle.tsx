import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import { Icon } from "./Icon";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * RockCycle — دورة الصخور (Cycle des roches): ثلاث عقد (نارية/رسوبية/
 * تحولية) على رؤوس مثلث تربطها أسهم عمليات دائرية تُرسم تباعاً —
 * تبريد وصلابة، تجويف وترسيب، تحول، وانصهار.
 */
export const RockCycle: React.FC<{
  rocks?: { label: string; term?: string; icon?: string }[];
  processes?: string[];
  domain?: string;
  delay?: number;
  rtl?: boolean;
}> = ({
  rocks,
  processes,
  domain,
  delay = 0,
  rtl = true,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "geology");

  const R = rocks && rocks.length === 3 ? rocks : [
    { label: "صخور نارية", term: "Roches magmatiques", icon: "mountain" },
    { label: "صخور رسوبية", term: "Roches sédimentaires", icon: "layers" },
    { label: "صخور تحولية", term: "Roches métamorphiques", icon: "atom" },
  ];
  const P = processes && processes.length === 6 ? processes : [
    "تبريد", "تجويف وترسيب", "تحول", "انصهار", "انصهار", "تحول",
  ];

  // مواقع رؤوس المثلث (٪ من الشاشة) — النارية أعلى، ثم مع عقارب الساعة
  const pos = [
    { x: 50, y: 22 },
    { x: 82, y: 74 },
    { x: 18, y: 74 },
  ];
  // مسارات الأسهم القوسية بين الرؤوس (بالترتيب) + مركز الشارة
  const arrows = [
    { from: 0, to: 1, cx: 72, cy: 40, label: 0 },  // نارية → رسوبية: تجويف
    { from: 1, to: 2, cx: 50, cy: 90, label: 1 },  // رسوبية → تحولية
    { from: 2, to: 0, cx: 28, cy: 40, label: 2 },  // تحولية → نارية
    { from: 1, to: 0, cx: 72, cy: 52, label: 3 },  // رسوبية → نارية: انصهار (عودة)
    { from: 2, to: 1, cx: 50, cy: 84, label: 4 },  // تحولية → رسوبية (عودة)
    { from: 0, to: 2, cx: 28, cy: 52, label: 5 },  // نارية → تحولية مباشرة
  ];

  const toPx = (p: { x: number; y: number }) => ({ x: (p.x / 100) * 1920, y: (p.y / 100) * 1080 });

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: rtl ? "rtl" : "ltr" }}>
      <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        <defs>
          <marker id="rockArrow" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
            <path d="M0,0 L10,5 L0,10 z" fill={alpha(accent, 0.95)} />
          </marker>
        </defs>
        {arrows.map((a, i) => {
          const draw = spring({ frame: frame - delay - DUR.short - (i + 3) * STAGGER, fps, config: SPRING });
          if (draw <= 0.01) return null;
          const A = toPx(pos[a.from]);
          const B = toPx(pos[a.to]);
          const C = toPx({ x: a.cx, y: a.cy });
          // نقطة بداية/نهاية منحازة عن مركز العقدة (الحد الخارجي)
          const shrink = 0.78;
          const sx = A.x + (C.x - A.x) * (1 - shrink);
          const sy = A.y + (C.y - A.y) * (1 - shrink);
          const ex = B.x + (C.x - B.x) * (1 - shrink);
          const ey = B.y + (C.y - B.y) * (1 - shrink);
          return (
            <path
              key={i}
              d={`M ${sx} ${sy} Q ${C.x} ${C.y} ${ex} ${ey}`}
              stroke={alpha(accent, 0.85)}
              strokeWidth={3.5}
              fill="none"
              markerEnd="url(#rockArrow)"
              strokeLinecap="round"
              style={{ opacity: draw, strokeDasharray: 1400, strokeDashoffset: 1400 * (1 - draw) }}
            />
          );
        })}
      </svg>

      {/* العقد الثلاث */}
      {R.map((r, i) => {
        const p = pos[i];
        const inS = spring({ frame: frame - delay - i * STAGGER, fps, config: { ...SPRING, stiffness: 220, mass: 0.6 } });
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: `${p.x}%`,
              top: `${p.y}%`,
              transform: `translate(-50%, -50%) scale(${Math.max(inS, 0.001)})`,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 10,
              padding: "22px 34px",
              background: PANEL.background,
              border: `2px solid ${alpha(accent, 0.7)}`,
              borderRadius: RADIUS.l,
              minWidth: 260,
            }}
          >
            {r.icon ? <Icon name={r.icon} size={54} color={accent} static /> : null}
            <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.caption + 2, color: COLORS.text.primary, textAlign: "center" }}>
              {r.label}
            </span>
            {r.term ? (
              <span style={{ fontFamily: FONTS.body, fontSize: 20, color: COLORS.text.muted, direction: "ltr" }}>
                {r.term}
              </span>
            ) : null}
          </div>
        );
      })}

      {/* شارات العمليات على منحنيات الأسهم */}
      {arrows.map((a, i) => {
        const inS = spring({ frame: frame - delay - DUR.medium - (i + 3) * STAGGER, fps, config: SPRING });
        if (inS <= 0.01) return null;
        const C = toPx({ x: a.cx, y: a.cy });
        const dy = a.label < 3 ? -26 : 26;
        return (
          <div
            key={`p${i}`}
            style={{
              position: "absolute",
              left: `${(C.x / 1920) * 100}%`,
              top: `${((C.y + dy) / 1080) * 100}%`,
              transform: `translate(-50%, -50%) scale(${Math.max(inS, 0.001)})`,
              padding: "7px 16px",
              background: alpha(COLORS.brand.primary, 0.16),
              border: `1px solid ${alpha(accent, 0.5)}`,
              borderRadius: RADIUS.s,
            }}
          >
            <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: 21, color: COLORS.text.primary }}>
              {P[a.label]}
            </span>
          </div>
        );
      })}
    </div>
  );
};
