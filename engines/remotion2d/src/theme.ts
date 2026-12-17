import { Easing } from "remotion";
import type { CSSProperties } from "react";

// ============================================================================
// Thème cinematic-quote — depuis C:\Users\fuji\Desktop\styles\cinematic-quote
// ============================================================================
export const COLORS = {
  bg: { deep: "#070707", deepest: "#050505", surface: "#1A1A1A", raised: "#2A2A2A", grid: "rgba(255,255,255,0.05)" },
  brand: { primary: "#F2B46D", primaryDeep: "#C4562E", secondary: "#C4562E", tertiary: "#F2B46D" },
  state: { success: "#F2B46D", warning: "#C4562E", danger: "#C4562E", info: "#F2B46D" },
  text: { primary: "#F3EEE4", secondary: "#F3EEE4", muted: "#8E8679", onBrand: "#070707" },
  domain: { biology: "#F2B46D", geology: "#F2B46D", hormone: "#F2B46D", genetics: "#F2B46D", anatomy: "#F2B46D" },
  panel: { fill: "#1A1A1A", border: "#2A2A2A" },
};

export const TEXT_SIZES = { hero: 96, title: 72, subtitle: 44, label: 38, caption: 30, chip: 26 };
export const SPACING = { xs: 8, s: 16, m: 24, l: 40, xl: 64, xxl: 96 };
export const RADIUS = { s: 6, m: 10, l: 16, pill: 999 };
export const STAGGER = 6;
export const DUR = { micro: 8, microShort: 12, microLong: 16, short: 16, medium: 24, mediumLong: 32, long: 32, longDouble: 64, macro: 48, macroDouble: 96 };
export const SPRING = { stiffness: 300, mass: 0.4, damping: 12 };

export const MOTION = {
  easingName: "ease-out-expo",
  easing: "cubic-bezier(0.19, 1, 0.22, 1)",
  zoomMax: 1.1,
  cutCadenceSeconds: { min: 3, max: 5 },
  genericMaxFrames: 90,
} as const;

const easingStops = [0.19, 1, 0.22, 1];
export const EASING = Easing.bezier(easingStops[0], easingStops[1], easingStops[2], easingStops[3]);

export const clampZoom = (scale: number): number => Math.min(Math.max(scale, 1), MOTION.zoomMax);

export const FONTS = {
  heading: '"Playfair Display", "Jost", "Segoe UI", sans-serif',
  body: '"Jost", "Segoe UI", sans-serif',
  title: '"Playfair Display", "Jost", "Segoe UI", sans-serif',
  subtitle: '"Playfair Display", "Jost", "Segoe UI", sans-serif',
  label: '"Jost", "Segoe UI", sans-serif',
  equation: '"Jost", "Segoe UI", sans-serif',
  caption: '"Jost", "Segoe UI", sans-serif',
  chip: '"Jost", "Segoe UI", sans-serif',
  icon: "icon",
};

export const VIDEO = { fps: 30, width: 1920, height: 1080, crf: 18 };
export const PANEL = { background: "#1A1A1A", border: "1.5px solid #2A2A2A" } as const;
export const GLASS = PANEL;

export const domainColor = (domain?: string): string => (domain && (COLORS.domain as Record<string, string>)[domain]) || COLORS.brand.primary;
export const stateColor = (tone: string): string => (COLORS.state as Record<string, string>)[tone] || COLORS.state.info;

export const alpha = (hex: string, a: number): string => {
  const h = hex.replace("#", "");
  const full = h.length === 3 ? [...h].map((c) => c + c).join("") : h;
  const r = parseInt(full.slice(0, 2), 16);
  const g = parseInt(full.slice(2, 4), 16);
  const b = parseInt(full.slice(4, 6), 16);
  return `rgba(${r},${g},${b},${a})`;
};

export const SURFACES = {
  gradientNavy: `linear-gradient(160deg, ${COLORS.bg.surface} 0%, ${COLORS.bg.deep} 52%, ${COLORS.bg.deepest} 100%)`,
  haloBrand: `radial-gradient(circle, ${alpha(COLORS.brand.primary, 0.16)} 0%, ${alpha(COLORS.brand.primary, 0)} 62%)`,
} as const;

export const SHADOWS = { softCard: "0 30px 80px rgba(0,0,0,0.45)", insetTop: `inset 0 1px 0 ${alpha(COLORS.text.primary, 0.18)}` } as const;
export const SHADOW = { card: SHADOWS.softCard } as const;

export const GLASS_CARD: CSSProperties = {
  background: alpha(COLORS.text.primary, 0.06),
  backdropFilter: "blur(14px)",
  WebkitBackdropFilter: "blur(14px)",
  border: `1px solid ${alpha(COLORS.text.primary, 0.14)}`,
  borderRadius: 28,
  boxShadow: `${SHADOWS.softCard}, ${SHADOWS.insetTop}`,
} as const;

export const countWords = (text: string): number => text.trim().split(/\s+/).filter(Boolean).length;
export const secondsToFrames = (seconds: number): number => Math.round(seconds * VIDEO.fps);

export const scene = {
  fonts: {
    heading: FONTS.heading,
    body: FONTS.body,
    title: FONTS.heading,
    subtitle: FONTS.heading,
    label: FONTS.body,
    equation: FONTS.body,
    caption: FONTS.body,
    chip: FONTS.body,
    icon: "icon",
    display: FONTS.heading,
  },
  sizes: {
    hero: TEXT_SIZES.hero,
    title: TEXT_SIZES.title,
    subtitle: TEXT_SIZES.subtitle,
    label: TEXT_SIZES.label,
    caption: TEXT_SIZES.caption,
    chip: TEXT_SIZES.chip,
    icon: TEXT_SIZES.chip,
    display: TEXT_SIZES.heading,
  },
  colors: COLORS,
  motion: MOTION,
  shadows: { softCard: SHADOWS.softCard, insetTop: SHADOWS.insetTop },
};

export const SCIENCE_LAB = scene;
export const SCIENCE_LAB_DEMO_DURATION = 300;

// Retro-compat: some scenes import `theme` directly
export const theme = scene;