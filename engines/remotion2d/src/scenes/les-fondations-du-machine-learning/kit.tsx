/**
 * Kit local du module « Les fondations du machine learning » (fr · LTR).
 *
 * نفس نمط عدة درس « الذات واللاذات »: ذرات بصرية مشتركة بين مشاهد الدرس
 * العشرة، لا تُلوّث المكتبة العامة (src/components) لأن دلالتها خاصة
 * بتعلّم الآلة (جدول بيانات، مخطط انتشار، عداد مؤقت، حلقة عامل-بيئة).
 *
 * كل الألوان والمدد من theme.ts حصراً — المنحنى الوحيد ease-out-expo،
 * بلا halo وبلا نبض (charte 2026 · anti-slop v3.8)، والاتجاه LTR.
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { COLORS, DUR, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, clampZoom, theme } from "../../theme";
import { Icon } from "../../components/Icon";

/* منحنى العلامة الوحيد ease-out-expo — يُستخرج من الثيم لا يُكتب رقماً */
const [bx1, by1, bx2, by2] = theme.motion.easing
  .match(/[\d.]+/g)
  ?.map((n) => Number(n)) ?? [0.19, 1, 0.22, 1];
export const EXPO = Easing.bezier(bx1, by1, bx2, by2);

/** تقدم 0→1 بمنحنى العلامة (ease-out-expo) */
export const expo = (frame: number, delay = 0, dur = DUR.medium): number =>
  interpolate(frame, [delay, delay + dur], [0, 1], {
    easing: EXPO,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** تقدم خطي محصور 0→1 (لعدّاد تنازلي) */
export const linear = (frame: number, from: number, to: number): number =>
  interpolate(frame, [from, to], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** مولد حتمي (LCG) — مواضع النقاط ثابتة في كل رندر */
export const rand = (seed: number): (() => number) => {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
};

/* ------------------------------------------------------------------ */
/* 1) حركة النبضات والمقاطع                                            */
/* ------------------------------------------------------------------ */

/**
 * Beat — مقطع زمني [from, to] يظهر ويختفي بتلاشٍ قصير (8 إطارات).
 * يحقّق إيقاع القطع 3-5 ث دون كتابة منطق في كل مشهد.
 */
export const Beat: React.FC<{
  from: number;
  to: number;
  children: React.ReactNode;
  style?: React.CSSProperties;
}> = ({ from, to, children, style }) => {
  const frame = useCurrentFrame();
  if (frame < from || frame > to) return null;
  const tIn = expo(frame, from, DUR.micro);
  const tOut = to - frame < DUR.micro ? expo(to - frame, 0, DUR.micro) : 1;
  const o = Math.min(tIn, tOut);
  if (o <= 0.001) return null;
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        opacity: o,
        transform: `translateY(${(1 - tIn) * 18}px)`,
        direction: "ltr",
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** لوحة كحلية معتمة بحد كحلي 65 (v3.8: بلا ظل وبلا شفافية) */
export const Card: React.FC<{
  children: React.ReactNode;
  delay?: number;
  accent?: string;
  style?: React.CSSProperties;
  pad?: number;
}> = ({ children, delay = 0, accent, style, pad = SPACING.m }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.medium);
  return (
    <div
      style={{
        background: COLORS.panel.fill,
        border: `1.5px solid ${accent ?? COLORS.panel.border}`,
        borderRadius: RADIUS.l,
        padding: pad,
        opacity: t,
        transform: `translateY(${(1 - t) * 22}px)`,
        direction: "ltr",
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** رقاقة نصية: كلمة + مصطلح لاتيني اختياري */
export const Chip: React.FC<{
  label: string;
  term?: string;
  delay?: number;
  accent?: string;
  icon?: string;
  size?: number;
  filled?: boolean;
}> = ({ label, term, delay = 0, accent, icon, size = TEXT_SIZES.chip, filled = false }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.short);
  const tone = accent ?? COLORS.orange.o30;
  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        gap: 10,
        padding: `10px 22px`,
        borderRadius: RADIUS.pill,
        background: filled ? tone : COLORS.panel.fill,
        border: `1.5px solid ${filled ? tone : alpha(tone, 0.55)}`,
        fontFamily: FONTS.body,
        fontWeight: 600,
        fontSize: size,
        color: filled ? COLORS.text.onBrand : COLORS.text.secondary,
        opacity: t,
        transform: `translateY(${(1 - t) * 14}px)`,
        whiteSpace: "nowrap",
      }}
    >
      {icon ? <Icon name={icon} size={size + 4} color={filled ? COLORS.text.onBrand : tone} static /> : null}
      {label}
      {term ? (
        <span style={{ fontFamily: FONTS.body, fontWeight: 400, fontSize: size - 4, color: filled ? COLORS.text.onBrand : tone }}>
          {term}
        </span>
      ) : null}
    </div>
  );
};

/** عنوان مشهد فرعي: كيكر برتقالي صغير + عنوان Playfair + مسطرة برتقالية */
export const Headline: React.FC<{
  title: string;
  kicker?: string;
  delay?: number;
  align?: "left" | "center";
  size?: number;
  maxWidth?: number;
}> = ({ title, kicker, delay = 0, align = "left", size = TEXT_SIZES.subtitle + 4, maxWidth = 1500 }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.medium);
  const t2 = expo(frame, delay + DUR.micro, DUR.medium);
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: 10,
        alignItems: align === "center" ? "center" : "flex-start",
        textAlign: align,
        maxWidth,
        opacity: t,
        transform: `translateY(${(1 - t) * 16}px)`,
        direction: "ltr",
      }}
    >
      {kicker ? (
        <div
          style={{
            fontFamily: FONTS.body,
            fontWeight: 700,
            fontSize: TEXT_SIZES.chip - 2,
            letterSpacing: "0.16em",
            textTransform: "uppercase",
            color: COLORS.orange.o60,
          }}
        >
          {kicker}
        </div>
      ) : null}
      <div
        style={{
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: size,
          color: COLORS.text.primary,
          lineHeight: 1.15,
        }}
      >
        {title}
      </div>
      <div
        style={{
          height: 4,
          width: 96,
          borderRadius: 3,
          background: COLORS.brand.primary,
          transform: `scaleX(${t2})`,
          transformOrigin: "left",
        }}
      />
    </div>
  );
};

/* ------------------------------------------------------------------ */
/* 2) البيانات — عيّنة تدريب مشتركة بين S05 و S09                      */
/* ------------------------------------------------------------------ */

export type MLClass = "chat" | "chien";
export type MLSample = { taille: number; poids: number; classe: MLClass };

/** عيّنة التدريب الوحيدة للدرس (مصدر S05 وS09): 5 حيوانات مُسمّاة */
export const ML_SAMPLES: MLSample[] = [
  { taille: 92, poids: 133, classe: "chat" },
  { taille: 105, poids: 170, classe: "chien" },
  { taille: 87, poids: 135, classe: "chat" },
  { taille: 103, poids: 155, classe: "chien" },
  { taille: 107, poids: 150, classe: "chien" },
];

/** الحيوان الجديد المراد تصنيفه (S05) */
export const ML_NEW: MLSample = { taille: 105, poids: 140, classe: "chien" };

/** لون الفئة داخل المخطط: القط دائماً الأفتح، والكلب Orange 100 */
export const classColor = (c: MLClass): string =>
  c === "chat" ? COLORS.orange.o30 : COLORS.brand.primary;

/* ------------------------------------------------------------------ */
/* 3) ScatterPlot — مخطط انتشار بأبعاد Taille / Poids                  */
/* ------------------------------------------------------------------ */

export type PlotPoint = {
  x: number;
  y: number;
  cls?: MLClass;
  /** موضع البداية لمحاكاة التجمّع (S08) */
  from?: { x: number; y: number };
  delay?: number;
};

/**
 * ScatterPlot — مخطط انتشار بأبعاد مسماة، ونقاط اختيارية التلوين بالفئة،
 * وخطّ فاصل مستقيم (frontière) يُرسم تدريجياً، وأشكال بيضاوية للعناقيد.
 * مُستعمل في S08 (تجمّع) وS09 (مقارنة) — نفس البنية البصرية.
 */
export const ScatterPlot: React.FC<{
  points: PlotPoint[];
  width?: number;
  height?: number;
  xLabel: string;
  yLabel: string;
  /** تلوين النقاط بالفئة (supervisé) أو رمادي موحّد (non-supervisé) */
  colorByClass?: boolean;
  /** الخط الفاصل: نقطتان في فضاء البيانات */
  boundary?: { from: { x: number; y: number }; to: { x: number; y: number }; delay?: number };
  clusters?: { cx: number; cy: number; rx: number; ry: number; tint: string; delay?: number; label?: string }[];
  delay?: number;
  /** مدة انتقال النقاط من from إلى to (إطارات) */
  moveFrames?: number;
  caption?: string;
}> = ({
  points,
  width = 720,
  height = 440,
  xLabel,
  yLabel,
  colorByClass = false,
  boundary,
  clusters,
  delay = 0,
  moveFrames = DUR.reveal,
  caption,
}) => {
  const frame = useCurrentFrame();

  const pad = { left: 78, right: 26, top: 26, bottom: 62 };
  const innerW = width - pad.left - pad.right;
  const innerH = height - pad.top - pad.bottom;
  const dx: [number, number] = [80, 115];
  const dy: [number, number] = [115, 185];

  const px = (x: number) => pad.left + ((x - dx[0]) / (dx[1] - dx[0])) * innerW;
  const py = (y: number) => pad.top + innerH - ((y - dy[0]) / (dy[1] - dy[0])) * innerH;

  const xTicks = [80, 95, 110];
  const yTicks = [120, 150, 180];

  return (
    <div style={{ position: "relative", width, height, direction: "ltr" }}>
      <svg width={width} height={height} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
        {/* منطقة الرسم */}
        <rect
          x={pad.left}
          y={pad.top}
          width={innerW}
          height={innerH}
          fill="none"
          stroke={COLORS.panel.border}
          strokeWidth={1.5}
        />
        {/* الشبكة الخفيفة */}
        {xTicks.map((v) => (
          <line
            key={`gx-${v}`}
            x1={px(v)}
            y1={pad.top}
            x2={px(v)}
            y2={pad.top + innerH}
            stroke={alpha(COLORS.text.primary, 0.07)}
            strokeWidth={1}
          />
        ))}
        {yTicks.map((v) => (
          <line
            key={`gy-${v}`}
            x1={pad.left}
            y1={py(v)}
            x2={pad.left + innerW}
            y2={py(v)}
            stroke={alpha(COLORS.text.primary, 0.07)}
            strokeWidth={1}
          />
        ))}

        {/* قيم المحورين */}
        {xTicks.map((v) => (
          <text
            key={`tx-${v}`}
            x={px(v)}
            y={pad.top + innerH + 30}
            fill={COLORS.text.muted}
            fontSize={20}
            fontFamily={FONTS.body}
            textAnchor="middle"
          >
            {v}
          </text>
        ))}
        {yTicks.map((v) => (
          <text
            key={`ty-${v}`}
            x={pad.left - 14}
            y={py(v) + 7}
            fill={COLORS.text.muted}
            fontSize={20}
            fontFamily={FONTS.body}
            textAnchor="end"
          >
            {v}
          </text>
        ))}

        {/* العناقيد — أشكال بيضاوية قبل النقاط */}
        {clusters?.map((c, i) => {
          const t = expo(frame, delay + (c.delay ?? 0), DUR.long);
          const ryPx = (c.ry / (dy[1] - dy[0])) * innerH;
          return (
            <g key={`cl-${i}`} opacity={t}>
              <ellipse
                cx={px(c.cx)}
                cy={py(c.cy)}
                rx={(c.rx / (dx[1] - dx[0])) * innerW}
                ry={ryPx}
                fill={alpha(c.tint, 0.12)}
                stroke={alpha(c.tint, 0.7)}
                strokeWidth={2}
                strokeDasharray="7 6"
              />
              {c.label ? (
                <text
                  x={px(c.cx)}
                  y={py(c.cy) - ryPx - 14}
                  textAnchor="middle"
                  fill={c.tint}
                  fontSize={21}
                  fontFamily={FONTS.body}
                  fontWeight={600}
                >
                  {c.label}
                </text>
              ) : null}
            </g>
          );
        })}

        {/* الخط الفاصل */}
        {boundary
          ? (() => {
              const t = expo(frame, delay + (boundary.delay ?? 0), DUR.reveal);
              return (
                <line
                  x1={px(boundary.from.x)}
                  y1={py(boundary.from.y)}
                  x2={px(boundary.to.x)}
                  y2={py(boundary.to.y)}
                  stroke={COLORS.brand.primary}
                  strokeWidth={4}
                  strokeLinecap="round"
                  pathLength={1}
                  strokeDasharray="1"
                  strokeDashoffset={1 - t}
                />
              );
            })()
          : null}

        {/* النقاط */}
        {points.map((p, i) => {
          const t = expo(frame, delay + (p.delay ?? i * 2), DUR.short);
          const move = p.from
            ? expo(frame, delay + (p.delay ?? i * 2), moveFrames)
            : 1;
          const x = p.from ? p.from.x + (p.x - p.from.x) * move : p.x;
          const y = p.from ? p.from.y + (p.y - p.from.y) * move : p.y;
          const r = 9;
          return (
            <g key={`pt-${i}`} opacity={t} transform={`translate(${px(x)} ${py(y)}) scale(${0.6 + 0.4 * t})`}>
              {p.cls === "chien" ? (
                <rect x={-r} y={-r} width={r * 2} height={r * 2} rx={2.5} fill={classColor("chien")} />
              ) : (
                <circle r={r} fill={classColor("chat")} />
              )}
              {!colorByClass ? (
                <circle
                  r={r + 2.5}
                  fill={COLORS.text.muted}
                  opacity={p.from ? Math.max(0, 0.88 * (1 - Math.min(1, move * 1.15))) : 1}
                />
              ) : null}
            </g>
          );
        })}
      </svg>

      {/* أسماء المحورين */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 0,
          width: pad.left - 12,
          height: pad.top + innerH,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: FONTS.body,
          fontWeight: 600,
          fontSize: 22,
          color: COLORS.text.secondary,
          transform: "rotate(-90deg)",
          transformOrigin: "center",
        }}
      >
        {yLabel}
      </div>
      <div
        style={{
          position: "absolute",
          left: pad.left,
          width: innerW,
          bottom: 4,
          textAlign: "center",
          fontFamily: FONTS.body,
          fontWeight: 600,
          fontSize: 22,
          color: COLORS.text.secondary,
        }}
      >
        {xLabel}
      </div>

      {caption ? (
        <div
          style={{
            position: "absolute",
            right: 8,
            top: -34,
            fontFamily: FONTS.body,
            fontWeight: 600,
            fontSize: TEXT_SIZES.chip - 2,
            color: COLORS.orange.o60,
            opacity: expo(frame, delay + DUR.short, DUR.medium),
          }}
        >
          {caption}
        </div>
      ) : null}
    </div>
  );
};

/* ------------------------------------------------------------------ */
/* 4) DataTable — جدول features / labels                               */
/* ------------------------------------------------------------------ */

/**
 * DataTable — جدول بيانات يُكشف سطراً سطراً، مع تمييز أعمدة الخصائص (features)
 * عن عمود الهدف (label) وسماح بسطر «جديد» مفصول بخط برتقالي.
 */
export const DataTable: React.FC<{
  columns: { label: string; kind?: "feature" | "label" }[];
  rows: { cells: string[]; reveal: number }[];
  newRow?: { cells: string[]; reveal: number };
  width?: number;
  delay?: number;
}> = ({ columns, rows, newRow, width = 640, delay = 0 }) => {
  const frame = useCurrentFrame();
  const cols = `${columns.map(() => "1fr").join(" ")}`;

  const headT = expo(frame, delay, DUR.medium);

  const renderRow = (cells: string[], reveal: number, isNew: boolean) => {
    const t = expo(frame, reveal, DUR.short);
    return (
      <div
        key={cells.join("-") + String(reveal)}
        style={{
          display: "grid",
          gridTemplateColumns: cols,
          alignItems: "center",
          padding: "14px 18px",
          borderTop: isNew ? `2px solid ${COLORS.brand.primary}` : `1px solid ${alpha(COLORS.text.primary, 0.08)}`,
          background: isNew ? COLORS.bg.raised : "transparent",
          opacity: t,
          transform: `translateX(${(1 - t) * -18}px)`,
        }}
      >
        {cells.map((c, i) => {
          const isLabelCol = columns[i]?.kind === "label";
          const isUnknown = isNew && isLabelCol;
          return (
            <div
              key={i}
              style={{
                fontFamily: FONTS.body,
                fontWeight: isUnknown || isLabelCol ? 700 : 500,
                fontSize: 30,
                fontVariantNumeric: "tabular-nums",
                color: isUnknown ? COLORS.brand.primary : isLabelCol ? COLORS.text.primary : COLORS.text.secondary,
                textAlign: i === 0 ? "left" : "center",
              }}
            >
              {c}
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <div
      style={{
        width,
        direction: "ltr",
        background: COLORS.panel.fill,
        border: `1.5px solid ${COLORS.panel.border}`,
        borderRadius: RADIUS.l,
        overflow: "hidden",
        opacity: headT,
        transform: `translateY(${(1 - headT) * 20}px)`,
      }}
    >
      <div
        style={{
          display: "grid",
          gridTemplateColumns: cols,
          padding: "16px 18px",
          background: COLORS.bg.raised,
        }}
      >
        {columns.map((c, i) => (
          <div
            key={c.label}
            style={{
              fontFamily: FONTS.body,
              fontWeight: 700,
              fontSize: TEXT_SIZES.chip - 2,
              letterSpacing: "0.06em",
              textTransform: "uppercase",
              color: c.kind === "label" ? COLORS.brand.primary : COLORS.orange.o30,
              textAlign: i === 0 ? "left" : "center",
            }}
          >
            {c.label}
          </div>
        ))}
      </div>
      {rows.map((r) => renderRow(r.cells, r.reveal, false))}
      {newRow ? renderRow(newRow.cells, newRow.reveal, true) : null}
    </div>
  );
};

/* ------------------------------------------------------------------ */
/* 5) TimerRing — عدّاد تنازلي دائري للاختبار                           */
/* ------------------------------------------------------------------ */

export const TimerRing: React.FC<{
  size?: number;
  seconds: number;
  from: number;
  to: number;
  revealedAt: number;
}> = ({ size = 190, seconds, from, to, revealedAt }) => {
  const frame = useCurrentFrame();
  const stroke = 10;
  const r = (size - stroke) / 2;
  const circ = 2 * Math.PI * r;
  const p = linear(frame, from, to);
  const remaining = Math.max(0, 1 - p);
  const revealed = frame >= revealedAt;
  const t = expo(frame, from, DUR.medium);

  return (
    <div style={{ position: "relative", width: size, height: size, opacity: t, direction: "ltr" }}>
      <svg width={size} height={size} style={{ transform: "rotate(-90deg)" }}>
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={alpha(COLORS.text.primary, 0.12)}
          strokeWidth={stroke}
        />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={r}
          fill="none"
          stroke={revealed ? COLORS.state.success : COLORS.brand.primary}
          strokeWidth={stroke}
          strokeLinecap="round"
          strokeDasharray={circ}
          strokeDashoffset={circ * (1 - remaining)}
        />
      </svg>
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontFamily: FONTS.heading,
          fontWeight: 800,
          fontSize: 56,
          color: revealed ? COLORS.state.success : COLORS.text.primary,
        }}
      >
        {revealed ? "✓" : Math.ceil(seconds * remaining)}
      </div>
    </div>
  );
};

/* ------------------------------------------------------------------ */
/* 6) RLLoop — رسم مصغّر لحلقة Agent ↔ Environnement                   */
/* ------------------------------------------------------------------ */

/**
 * RLLoop — وكيل ومحيط بسهمين: action ذهاباً وrécompense إياباً.
 * يُستعمل في S12 داخل عمود Renforcement (S10 يُنجز بـ Manim).
 */
export const RLLoop: React.FC<{ width?: number; height?: number; delay?: number }> = ({
  width = 460,
  height = 150,
  delay = 0,
}) => {
  const frame = useCurrentFrame();
  const boxW = width * 0.38;
  const boxH = 54;
  const yMid = height / 2;
  const t1 = expo(frame, delay, DUR.reveal);
  const t2 = expo(frame, delay + DUR.medium, DUR.reveal);

  const box = (x: number, label: string) => (
    <g>
      <rect
        x={x}
        y={yMid - boxH / 2}
        width={boxW}
        height={boxH}
        rx={8}
        fill={COLORS.panel.fill}
        stroke={alpha(COLORS.brand.primary, 0.6)}
        strokeWidth={1.5}
      />
      <text
        x={x + boxW / 2}
        y={yMid + 8}
        textAnchor="middle"
        fill={COLORS.text.primary}
        fontSize={Math.min(24, (boxW - 16) / (label.length * 0.58))}
        fontFamily={FONTS.body}
        fontWeight={600}
      >
        {label}
      </text>
    </g>
  );

  const ax = boxW;
  const bx = width - boxW;

  return (
    <svg width={width} height={height} style={{ direction: "ltr", overflow: "visible" }}>
      {box(0, "Agent")}
      {box(width - boxW, "Environnement")}
      {/* action : Agent → Environnement */}
      <line
        x1={ax + 6}
        y1={yMid - 16}
        x2={bx - 6}
        y2={yMid - 16}
        stroke={COLORS.brand.primary}
        strokeWidth={2.5}
        pathLength={1}
        strokeDasharray="1"
        strokeDashoffset={1 - t1}
      />
      <text
        x={width / 2}
        y={yMid - 26}
        textAnchor="middle"
        fill={COLORS.orange.o60}
        fontSize={19}
        fontFamily={FONTS.body}
        fontWeight={600}
        opacity={t1}
      >
        action
      </text>
      {/* récompense : Environnement → Agent */}
      <line
        x1={bx - 6}
        y1={yMid + 16}
        x2={ax + 6}
        y2={yMid + 16}
        stroke={COLORS.orange.o30}
        strokeWidth={2.5}
        pathLength={1}
        strokeDasharray="1"
        strokeDashoffset={1 - t2}
      />
      <text
        x={width / 2}
        y={yMid + 38}
        textAnchor="middle"
        fill={COLORS.text.muted}
        fontSize={19}
        fontFamily={FONTS.body}
        fontWeight={600}
        opacity={t2}
      >
        récompense
      </text>
    </svg>
  );
};

/* ------------------------------------------------------------------ */
/* 7) Fade — دخول/خروج المشهد وفق transitions.in/out                    */
/* ------------------------------------------------------------------ */

/** Fade — تلاشٍ داخل/خارج المشهد (transition fade) بلا لمس بنية الحاوية */
export const Fade: React.FC<{ children: React.ReactNode; inFrames?: number; outFrames?: number }> = ({
  children,
  inFrames = DUR.micro,
  outFrames = DUR.medium,
}) => {
  const frame = useCurrentFrame();
  const tIn = expo(frame, 0, inFrames);
  return (
    <AbsoluteFill style={{ opacity: tIn, direction: "ltr" }}>
      {children}
      <FadeOut frames={outFrames} />
    </AbsoluteFill>
  );
};

const FadeOut: React.FC<{ frames: number }> = ({ frames }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const left = durationInFrames - frame;
  if (left > frames) return null;
  const o = (frames - left) / frames;
  return (
    <AbsoluteFill
      style={{ backgroundColor: COLORS.bg.deep, opacity: Math.max(0, Math.min(1, o)), pointerEvents: "none" }}
    />
  );
};

/** تدرّج حركة المخطط المستقر (Ken Burns) بلا تجاوز 110٪ */
export const steadyZoom = (frame: number, durationInFrames: number): number =>
  clampZoom(1 + 0.04 * (durationInFrames > 1 ? frame / (durationInFrames - 1) : 0));
