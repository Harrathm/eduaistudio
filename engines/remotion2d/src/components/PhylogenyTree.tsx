import React from "react";
import { spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, PANEL, RADIUS, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";

/**
 * PhylogenyTree — الشجرة القرابية (Arbre phylogénétique): عقد أصناف
 * تربطها فروع قائمة الزوايا (cladogramme) تُرسم تباعاً من الجذر، مع
 * شارات الخصائص المشتقة على مواضع التفرع. الجذر يمين RTL.
 */
export const PhylogenyTree: React.FC<{
  nodes: { id: string; label: string; term?: string; x: number; y: number }[];
  edges: { from: string; to: string; character?: string }[];
  rootId: string;
  domain?: string;
  delay?: number;
  rtl?: boolean;
}> = ({ nodes, edges, rootId, domain, delay = 0, rtl = true }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const accent = domainColor(domain ?? "biology");

  const byId = Object.fromEntries(nodes.map((n) => [n.id, n]));
  const px = (n: { x: number; y: number }) => ({
    x: (n.x / 100) * 1560 + 180,
    y: (n.y / 100) * 900 + 90,
  });

  // ترتيب الرسم: من الجذر عبر اتصالات القرب (BFS)
  const order = [rootId];
  const queue = [rootId];
  const seen = new Set([rootId]);
  while (queue.length) {
    const cur = queue.shift() as string;
    for (const e of edges) {
      const next = e.from === cur ? e.to : e.to === cur ? e.from : null;
      if (next && !seen.has(next)) {
        seen.add(next);
        order.push(next);
        queue.push(next);
      }
    }
  }
  const stepOf = (id: string) => Math.max(0, order.indexOf(id));

  // فرع قائم الزوايا: أفقياً من الأب ثم عمودياً نحو الابن (نمط cladogramme)
  const drawEdge = (e: { from: string; to: string; character?: string }, i: number) => {
    const a = byId[e.from];
    const b = byId[e.to];
    if (!a || !b) return null;
    const A = px(a);
    const B = px(b);
    const draw = spring({ frame: frame - delay - DUR.short - stepOf(e.to) * STAGGER * 1.5, fps, config: SPRING });
    if (draw <= 0.01) return null;
    // نقطة الانعطاف: نفس أفقي الأب وعمودي الابن
    const midX = rtl ? Math.max(A.x, B.x) : Math.min(A.x, B.x);
    const path = `M ${A.x} ${A.y} L ${midX} ${A.y} L ${midX} ${B.y} L ${B.x} ${B.y}`;
    const charIn = spring({ frame: frame - delay - DUR.short - (stepOf(e.to) + 1) * STAGGER * 1.5, fps, config: SPRING });
    return (
      <React.Fragment key={`e${i}`}>
        <path
          d={path}
          stroke={alpha(accent, 0.85)}
          strokeWidth={3.5}
          fill="none"
          strokeLinecap="round"
          strokeDasharray={2200}
          strokeDashoffset={2200 * (1 - draw)}
        />
        {e.character && charIn > 0.01 ? (
          <g style={{ opacity: charIn }}>
            <rect
              x={midX - 62}
              y={(A.y + B.y) / 2 - 17}
              width={124}
              height={34}
              rx={8}
              fill={alpha(COLORS.brand.primary, 0.18)}
              stroke={alpha(accent, 0.55)}
            />
            <text
              x={midX}
              y={(A.y + B.y) / 2 + 6}
              textAnchor="middle"
              fontFamily={FONTS.body}
              fontSize={21}
              fontWeight={700}
              fill={COLORS.text.primary}
            >
              {e.character}
            </text>
          </g>
        ) : null}
      </React.Fragment>
    );
  };

  return (
    <div style={{ position: "relative", width: "100%", height: "100%", direction: rtl ? "rtl" : "ltr" }}>
      <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        {edges.map((e, i) => drawEdge(e, i))}
      </svg>

      {/* عقد الأصناف */}
      {nodes.map((n) => {
        const inS = spring({
          frame: frame - delay - DUR.short - stepOf(n.id) * STAGGER * 1.5 + 6,
          fps,
          config: { ...SPRING, stiffness: 220, mass: 0.6 },
        });
        const P = px(n);
        const isRoot = n.id === rootId;
        return (
          <div
            key={n.id}
            style={{
              position: "absolute",
              left: `${(P.x / 1920) * 100}%`,
              top: `${(P.y / 1080) * 100}%`,
              transform: `translate(-50%, -50%) scale(${Math.max(inS, 0.001)})`,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: 4,
              padding: isRoot ? "16px 30px" : "12px 22px",
              background: PANEL.background,
              border: `2px solid ${isRoot ? accent : alpha(accent, 0.55)}`,
              borderRadius: RADIUS.m,
            }}
          >
            <span style={{ fontFamily: FONTS.heading, fontWeight: 700, fontSize: TEXT_SIZES.caption - 2, color: COLORS.text.primary, textAlign: "center" }}>
              {n.label}
            </span>
            {n.term ? (
              <span style={{ fontFamily: FONTS.body, fontSize: 19, color: COLORS.text.muted, direction: "ltr" }}>
                {n.term}
              </span>
            ) : null}
          </div>
        );
      })}
    </div>
  );
};
