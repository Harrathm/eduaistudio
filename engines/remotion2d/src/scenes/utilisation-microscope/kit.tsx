/**
 * Kit local du cours « utilisation-microscope » (ar RTL, 7ème année de base).
 *
 * Michrophone visuel du schéma p.114 du manuel : Microscope (SVG plat,
 * charte 2026) avec patins rotatifs, miroir orientable et faisceau lumineux
 * pilotables par props — réutilisé par S04/S05/S06/S08/S12/S13 et la
 * seconde fournée S16–S29. Helpers RTL : expo (ease-out-expo du thème),
 * Fade, Headline, Card, Chip. Aucun halo, aucun dégradé décoratif (v3.8).
 */
import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { COLORS, DUR, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, clampZoom, domainColor, theme } from "../../theme";
import { Icon } from "../../components/Icon";

/* ease-out-expo depuis le thème (config/eduai.theme.json) */
const [bx1, by1, bx2, by2] = theme.motion.easing.match(/[\d.]+/g)?.map((n) => Number(n)) ?? [0.19, 1, 0.22, 1];
export const EXPO = Easing.bezier(bx1, by1, bx2, by2);

/** Progression 0→1 ease-out-expo entre delay et delay+dur */
export const expo = (frame: number, delay = 0, dur = DUR.medium): number =>
  interpolate(frame, [delay, delay + dur], [0, 1], { easing: EXPO, extrapolateLeft: "clamp", extrapolateRight: "clamp" });

/** Progression linéaire 0→1 */
export const linear = (frame: number, from: number, to: number): number =>
  interpolate(frame, [from, to], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

/** Zoom progressif plafonné à 110 % (règle MOTION.zoomMax) */
export const steadyZoom = (frame: number, durationInFrames: number): number =>
  clampZoom(1 + 0.03 * (durationInFrames > 1 ? frame / (durationInFrames - 1) : 0));

/** Fondu entrée + sortie propre (kind fade des transitions du storyboard) */
export const Fade: React.FC<{ children: React.ReactNode; outFrames?: number }> = ({ children, outFrames = 12 }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const tIn = expo(frame, 0, DUR.micro);
  const left = durationInFrames - frame;
  const out = left < outFrames ? Math.max(0, left / outFrames) : 1;
  return (
    <AbsoluteFill style={{ opacity: Math.min(tIn, out), direction: "rtl" }}>
      {children}
    </AbsoluteFill>
  );
};

/** Titre RTL : kicker orange, titre blanc, filet qui se déploie depuis la droite */
export const Headline: React.FC<{
  title: string;
  kicker?: string;
  delay?: number;
  align?: "right" | "center";
  size?: number;
}> = ({ title, kicker, delay = 0, align = "right", size = TEXT_SIZES.subtitle }) => {
  const frame = useCurrentFrame();
  const t = expo(frame, delay, DUR.medium);
  const t2 = expo(frame, delay + DUR.micro, DUR.medium);
  const center = align === "center";
  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: 10,
        alignItems: center ? "center" : "flex-end",
        textAlign: center ? "center" : "right",
        direction: "rtl",
        opacity: t,
        transform: `translateY(${(1 - t) * 16}px)`,
      }}
    >
      {kicker ? (
        <div style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.chip - 2, color: COLORS.orange.o60 }}>
          {kicker}
        </div>
      ) : null}
      <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: size, color: COLORS.text.primary, lineHeight: 1.2 }}>
        {title}
      </div>
      <div
        style={{
          height: 4,
          width: 160,
          borderRadius: 3,
          background: COLORS.brand.primary,
          transform: `scaleX(${t2})`,
          transformOrigin: "right",
        }}
      />
    </div>
  );
};

/** Panneau plat RTL (navy opaque + filet) avec entrée douce */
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
        direction: "rtl",
        ...style,
      }}
    >
      {children}
    </div>
  );
};

/** Pastille RTL : libellé + terme français optionnel + icône optionnelle */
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
        display: "inline-flex",
        alignItems: "center",
        gap: 10,
        padding: "10px 22px",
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
        direction: "rtl",
      }}
    >
      {icon ? <Icon name={icon} size={size + 4} color={filled ? COLORS.text.onBrand : tone} static /> : null}
      {label}
      {term ? (
        <span style={{ fontWeight: 400, fontSize: size - 4, color: filled ? COLORS.text.onBrand : tone }}>{term}</span>
      ) : null}
    </div>
  );
};

/* ------------------------------------------------------------------ */
/* Microscope — schéma plat repris de la p.114 du manuel                */
/* tube central, patins à gauche, disque + objectifs, mائدة, miroir.   */
/* Points d'ancrage (viewBox 640×780) pour DiagramLabel :               */
/*  eyepiece (288,58) · tube (262,210) · bigKnob (210,255)              */
/*  smallKnob (210,340) · arm (420,300) · nosepiece (375,392)           */
/*  objective (288,488) · clips (245,505) · stage (470,535)             */
/*  mirror (288,625) · base (220,712)                                   */
/* ------------------------------------------------------------------ */

export type MicroHighlight =
  | "eyepiece" | "tube" | "bigKnob" | "smallKnob" | "arm" | "nosepiece"
  | "objective" | "clips" | "stage" | "mirror" | "base";

export const Microscope: React.FC<{
  width?: number;
  highlight?: MicroHighlight;
  bigKnobDeg?: number;
  smallKnobDeg?: number;
  nosepieceDeg?: number;
  objHighlightAngle?: number;
  mirrorDeg?: number;
  mirrorFace?: "flat" | "concave";
  beamT?: number;
  beamMode?: "flat" | "concave";
  showSun?: boolean;
  showSlide?: boolean;
  opacity?: number;
}> = ({
  width = 640,
  highlight,
  bigKnobDeg = 0,
  smallKnobDeg = 0,
  nosepieceDeg = 0,
  objHighlightAngle = 0,
  mirrorDeg = 0,
  mirrorFace = "flat",
  beamT = 0,
  beamMode = "flat",
  showSun = false,
  showSlide = true,
  opacity = 1,
}) => {
  const H = 780;
  const height = Math.round((H / 640) * width);
  const raised = COLORS.bg.raised;
  const edge = COLORS.panel.border;
  const light = COLORS.text.secondary;
  const hl = (id: MicroHighlight) => highlight === id;
  const strokeFor = (id: MicroHighlight, base: string) => (hl(id) ? COLORS.brand.primary : base);
  const widthFor = (id: MicroHighlight, base: number) => (hl(id) ? base + 2.5 : base);

  const objectives: { angle: number; len: number }[] = [
    { angle: -50, len: 58 },
    { angle: 0, len: 84 },
    { angle: 50, len: 46 },
  ];

  const knob = (cx: number, cy: number, r: number, deg: number, id: MicroHighlight) => (
    <g>
      <circle cx={cx} cy={cy} r={r} fill={COLORS.panel.fill} stroke={strokeFor(id, light)} strokeWidth={widthFor(id, 3)} />
      <g transform={`rotate(${deg} ${cx} ${cy})`} stroke={COLORS.orange.o30} strokeWidth={Math.max(3, r * 0.16)} strokeLinecap="round">
        <line x1={cx - r + 7} y1={cy} x2={cx + r - 7} y2={cy} />
        <line x1={cx} y1={cy - r + 7} x2={cx} y2={cy + r - 7} />
      </g>
      <circle cx={cx} cy={cy} r={Math.max(6, r * 0.3)} fill={raised} stroke={light} strokeWidth={2} />
    </g>
  );

  return (
    <svg width={width} height={height} viewBox={`0 0 640 ${H}`} style={{ overflow: "visible", opacity }}>
      {/* Soleil (S06/S13) */}
      {showSun ? (
        <g>
          <circle cx={84} cy={96} r={30} fill={COLORS.orange.o60} stroke={COLORS.brand.primary} strokeWidth={3} />
          <g stroke={COLORS.orange.o60} strokeWidth={5} strokeLinecap="round">
            {[0, 45, 90, 135, 180, 225, 270, 315].map((a) => {
              const rad = (a * Math.PI) / 180;
              return (
                <line
                  key={a}
                  x1={84 + 38 * Math.cos(rad)}
                  y1={96 + 38 * Math.sin(rad)}
                  x2={84 + 54 * Math.cos(rad)}
                  y2={96 + 54 * Math.sin(rad)}
                />
              );
            })}
          </g>
        </g>
      ) : null}

      {/* Base */}
      <polygon
        points="170,735 470,735 445,692 195,692"
        fill={raised}
        stroke={strokeFor("base", edge)}
        strokeWidth={widthFor("base", 2.5)}
        strokeLinejoin="round"
      />
      {/* Bras / pilier */}
      <path
        d="M440 692 L440 235 C440 185 412 165 362 165 L322 165 L322 202 L356 202 C382 202 397 218 397 248 L397 692 Z"
        fill={raised}
        stroke={strokeFor("arm", edge)}
        strokeWidth={widthFor("arm", 2.5)}
        strokeLinejoin="round"
      />
      {/* Axe des patins */}
      <rect x={208} y={247} width={150} height={16} fill={raised} stroke={edge} strokeWidth={2} />
      <rect x={208} y={332} width={150} height={16} fill={raised} stroke={edge} strokeWidth={2} />
      {knob(210, 255, 38, bigKnobDeg, "bigKnob")}
      {knob(210, 340, 25, smallKnobDeg, "smallKnob")}

      {/* Tube optique + عدسة عينية */}
      <rect
        x={262}
        y={86}
        width={52}
        height={298}
        fill={COLORS.panel.fill}
        stroke={strokeFor("tube", light)}
        strokeWidth={widthFor("tube", 3)}
      />
      <rect x={264} y={48} width={48} height={40} rx={6} fill={raised} stroke={strokeFor("eyepiece", light)} strokeWidth={widthFor("eyepiece", 3)} />
      <ellipse cx={288} cy={48} rx={24} ry={8} fill={COLORS.bg.deep} stroke={strokeFor("eyepiece", light)} strokeWidth={widthFor("eyepiece", 2.5)} />
      <circle cx={288} cy={48} r={9} fill={COLORS.brand.primary} />

      {/* Faisceau : soleil → miroir → عينة (mode plat ou convergent) */}
      {beamT > 0 ? (
        <g stroke={COLORS.brand.primary} strokeWidth={5} fill="none" strokeLinecap="round">
          {showSun ? (
            <path d="M112 118 L150 558 L255 612" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - Math.min(1, beamT * 1.6)} />
          ) : null}
          {beamMode === "concave" ? (
            <>
              <path d="M258 608 L288 512" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - beamT} />
              <path d="M318 608 L288 512" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - beamT} />
            </>
          ) : (
            <path d="M288 582 L288 495" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - beamT} />
          )}
          <path d="M288 495 L288 96" pathLength={1} strokeDasharray="1.5 0.6" strokeDashoffset={1 - beamT} strokeWidth={3.5} opacity={0.9} />
        </g>
      ) : null}

      {/* القرص المعدني + عدسات شيئية (tourelle rotative) */}
      <ellipse cx={288} cy={392} rx={100} ry={20} fill={raised} stroke={strokeFor("nosepiece", light)} strokeWidth={widthFor("nosepiece", 3)} />
      <g transform={`rotate(${nosepieceDeg} 288 392)`}>
        {objectives.map((o) => {
          const active = o.angle === objHighlightAngle && hl("objective");
          return (
            <g key={o.angle} transform={`rotate(${o.angle} 288 392)`}>
              <polygon
                points={`274,404 302,404 297,${404 + o.len} 279,${404 + o.len}`}
                fill={COLORS.panel.fill}
                stroke={active ? COLORS.brand.primary : light}
                strokeWidth={active ? 5 : 2.5}
                strokeLinejoin="round"
              />
              <ellipse cx={288} cy={404 + o.len} rx={9} ry={4} fill={COLORS.orange.o60} />
            </g>
          );
        })}
      </g>
      <circle cx={288} cy={392} r={15} fill={COLORS.panel.fill} stroke={strokeFor("nosepiece", light)} strokeWidth={widthFor("nosepiece", 2.5)} />

      {/* المائدة + support */}
      <rect x={398} y={548} width={42} height={66} fill={raised} stroke={edge} strokeWidth={2} />
      <rect
        x={168}
        y={522}
        width={344}
        height={26}
        rx={6}
        fill={raised}
        stroke={strokeFor("stage", light)}
        strokeWidth={widthFor("stage", 3)}
      />
      <ellipse cx={288} cy={535} rx={26} ry={7} fill={COLORS.bg.deep} />
      {/* المحضر + الماسكان */}
      {showSlide ? (
        <g>
          <rect x={218} y={502} width={150} height={17} rx={4} fill={light} stroke={COLORS.orange.o30} strokeWidth={2} />
          <ellipse cx={288} cy={510} rx={16} ry={6} fill={COLORS.orange.o60} />
          <rect x={268} y={494} width={40} height={13} fill={alpha(COLORS.text.primary, 0.25)} stroke={COLORS.text.primary} strokeWidth={1.5} />
          <g stroke={strokeFor("clips", COLORS.orange.o30)} strokeWidth={widthFor("clips", 2.5)} fill={COLORS.orange.o30}>
            <path d="M232 522 L232 494 L246 494 L246 509 L214 509 L214 522 Z" />
            <path d="M344 522 L344 494 L330 494 L330 509 L362 509 L362 522 Z" />
          </g>
        </g>
      ) : null}

      {/* المرآة */}
      <rect x={288} y={618} width={112} height={13} fill={raised} stroke={edge} strokeWidth={2} />
      <g transform={`rotate(${mirrorDeg} 288 625)`}>
        <circle cx={288} cy={625} r={46} fill={COLORS.panel.fill} stroke={strokeFor("mirror", light)} strokeWidth={widthFor("mirror", 3)} />
        {mirrorFace === "flat" ? (
          <line x1={258} y1={645} x2={318} y2={605} stroke={COLORS.brand.primary} strokeWidth={6} strokeLinecap="round" />
        ) : (
          <path d="M258 605 Q288 648 318 605" fill="none" stroke={COLORS.brand.primary} strokeWidth={6} strokeLinecap="round" />
        )}
      </g>
      {hl("mirror") ? <circle cx={288} cy={625} r={56} fill="none" stroke={alpha(COLORS.brand.primary, 0.5)} strokeWidth={2} strokeDasharray="6 6" /> : null}
      {hl("stage") ? <circle cx={470} cy={535} r={16} fill="none" stroke={alpha(COLORS.brand.primary, 0.5)} strokeWidth={2} strokeDasharray="6 6" /> : null}
    </svg>
  );
};

export { domainColor };
