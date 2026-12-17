/**
 * عدة مشاهد درس «الذات واللاذات» — ذرات بصرية مشتركة بجودة حرفية.
 * كل الألوان والمدد من الثيم حصراً (لا أرقام صلبة) — ease-out-expo المنحنى الوحيد.
 * مصدر مواقع الجزيئات: مولد حتمي (LCG) بنواة ثابتة => نفس الرندر في كل مرة.
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame } from "remotion";
import {COLORS, DUR, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, theme} from "../../theme";

/* منحنى العلامة الوحيد ease-out-expo — يُستخرج من الثيم لا يُكتب رقماً */
const [bx1, by1, bx2, by2] = theme.motion.easing
  .match(/[\d.]+/g)
  ?.map((n) => Number(n)) ?? [0.19, 1, 0.22, 1];
export const EXPO = Easing.bezier(bx1, by1, bx2, by2);

/** تقدم 0→1 بمنحنى العلامة (ease-out-expo) — انطلاقة سريعة ووصول مهيب بلا ارتداد */
export const expo = (frame: number, delay = 0, dur = DUR.medium): number =>
  interpolate(frame, [delay, delay + dur], [0, 1], {
    easing: EXPO,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** مولد عشوائي حتمي (LCG) — مواقع ثابتة للجزيئات قابلة لإعادة الإنتاج */
export const rand = (seed: number): (() => number) => {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
};

/** العقدة البرتقالية — توقيع العلامة: قرص Orange 100 صريح (العقدة = الفكرة) */
export const NodeDot: React.FC<{
  size?: number;
  delay?: number;
  pulse?: boolean;
  color?: string;
}> = ({ size = 14, delay = 0, color = COLORS.brand.primary }) => {
  // v3.8 anti-slop: العقدة قرص Orange 100 صريح — يظهر مرة ويبقى ثابتاً؛
  // الخاصية pulse تقبل للتوافق الرجعي لكنها لم تعد تفعل شيئاً (لا نبض ولا هالة)
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.short);
  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: "50%",
        backgroundColor: color,
        transform: `scale(${t})`,
      }}
    />
  );
};

/** مسح الفصل — شريط ضوئي Orange 60 يعبر الشاشة في 12 إطاراً (charte 2026) */
export const ChapterSweep: React.FC = () => {
  const frame = useCurrentFrame();
  const t = expo(frame, 0, DUR.medium);
  return (
    <AbsoluteFill style={{ zIndex: 70, pointerEvents: "none", overflow: "hidden" }}>
      <div
        style={{
          position: "absolute",
          top: 0,
          bottom: 0,
          width: "34%",
          right: `${-38 + t * 140}%`,
          transform: "skewX(-7deg)",
          background: alpha(COLORS.orange.o60, 0.35),
        }}
      />
    </AbsoluteFill>
  );
};

/** دخول ناعم من خلفية اللوحة السابقة — 8 إطارات (transitions charte) */
export const SceneFade: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const o = 1 - expo(frame, 0, DUR.micro);
  return (
    <AbsoluteFill>
      {children}
      {o > 0.004 ? (
        <AbsoluteFill
          style={{ backgroundColor: COLORS.bg.deep, opacity: o, zIndex: 65, pointerEvents: "none" }}
        />
      ) : null}
    </AbsoluteFill>
  );
};

/** بطاقة كحلية 85 معتمة بحد كحلي 65 — نمط اللوحات الموحد (charte 2026 · v3.8 anti-slop: بلا ظلال) */
export const GlassCard: React.FC<{
  children: React.ReactNode;
  delay?: number;
  style?: React.CSSProperties;
  accent?: string;
}> = ({ children, delay = 0, style, accent }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.reveal);
  return (
    <div
      style={{
        background: COLORS.panel.fill,
        border: `1.5px solid ${accent ?? COLORS.panel.border}`,
        borderRadius: RADIUS.l,
        opacity: t,
        transform: `translateY(${(1 - t) * 26}px)`,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** كرية حمراء بجسم كريمي — رسم مسطح (v3.8 anti-slop: أplat + حد، بلا تدرج داخلي ولا هالة) */
export const CellDisc: React.FC<{
  size: number;
  delay?: number;
  antigens?: { label: string; ax: number; ay: number }[];
}> = ({ size, delay = 0, antigens = [] }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.reveal);
  return (
    <div
      style={{
        position: "relative",
        width: size,
        height: size,
        borderRadius: "50%",
        transform: `scale(${t})`,
        background: COLORS.neutral.creme,
        border: `2px solid ${alpha(COLORS.neutral.gris, 0.45)}`,
      }}
    >
      {antigens.map((a, i) => {
        const at = expo(frame, delay + DUR.reveal + i * theme.motion.staggerFrames, DUR.short);
        const dot = Math.max(size * 0.075, 9);
        return (
          <div
            key={`${a.label}-${i}`}
            style={{
              position: "absolute",
              left: `${a.ax}%`,
              top: `${a.ay}%`,
              transform: `translate(-50%, -50%) scale(${at})`,
            }}
          >
            <div
              style={{
                width: dot,
                height: dot,
                borderRadius: "50%",
                background: COLORS.brand.primary,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                fontFamily: FONTS.heading,
                fontWeight: 800,
                fontSize: dot * 0.62,
                color: COLORS.text.onBrand,
                lineHeight: 1,
              }}
            >
              {a.label}
            </div>
          </div>
        );
      })}
    </div>
  );
};

/** راصّة على شكل Y — جسم مضاد مصلي يشتبك بين كريتين (SVG بحدود دافئة) */
export const YAb: React.FC<{ delay?: number; size?: number; flip?: boolean; drift?: number }> = ({
  delay = 0,
  size = 84,
  flip = false,
  drift = 0,
}) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.reveal);
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 60 64"
      style={{
        transform: `translateY(${(1 - t) * -26 + drift}px) scale(${flip ? -t : t}, ${t})`,
        opacity: t,
      }}
    >
      <path
        d="M30 62 L30 34 M30 34 L16 10 M30 34 L44 10"
        stroke={COLORS.orange.o60}
        strokeWidth={5}
        strokeLinecap="round"
        fill="none"
      />
      <circle cx="16" cy="10" r="4.4" fill={COLORS.orange.o30} />
      <circle cx="44" cy="10" r="4.4" fill={COLORS.orange.o30} />
      <circle cx="30" cy="34" r="3.2" fill={COLORS.brand.primary} />
    </svg>
  );
};

/** سطر نص عربي كبير بمحاذاة RTL — جسم المساعدات النصية */
export const BodyText: React.FC<{
  children: React.ReactNode;
  size?: number;
  color?: string;
  weight?: number;
  align?: "center" | "right";
}> = ({ children, size = TEXT_SIZES.caption, color = COLORS.text.secondary, weight = 500, align = "center" }) => (
  <div
    style={{
      fontFamily: FONTS.body,
      fontWeight: weight,
      fontSize: size,
      color,
      textAlign: align,
      lineHeight: 1.5,
    }}
  >
    {children}
  </div>
);

/** شارة رقم برتقالية بنص كحلي — نمط نقاط التركيب (Orange 100 + Navy 100 حصراً) */
export const FactBadge: React.FC<{ n: string; delay?: number; size?: number }> = ({
  n,
  delay = 0,
  size = 96,
}) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.reveal);
  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: "50%",
        background: COLORS.brand.primary,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        fontFamily: FONTS.heading,
        fontWeight: 800,
        fontSize: size * 0.44,
        color: COLORS.text.onBrand,
        transform: `scale(${t})`,
        flexShrink: 0,
      }}
    >
      {n}
    </div>
  );
};

/** فاصل عمودي رقيق بعقدة — يقسم المقارنات الثنائية */
export const DividerNode: React.FC<{ height?: number; delay?: number }> = ({ height = 300, delay = 0 }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.long);
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: SPACING.s,
        opacity: t,
      }}
    >
      <div
        style={{
          width: 2,
          height: (height / 2) - 14,
          background: alpha(COLORS.brand.primary, 0.7),
        }}
      />
      <NodeDot size={12} delay={delay + DUR.short} />
      <div
        style={{
          width: 2,
          height: (height / 2) - 14,
          background: alpha(COLORS.brand.primary, 0.7),
        }}
      />
    </div>
  );
};
