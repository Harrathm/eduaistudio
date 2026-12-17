import React from "react";
import { interpolate, interpolateColors, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB, alpha } from "../theme";

/**
 * IndicatorVial — bécher vecteur du profil Science Lab avec virage
 * d'indicateur (signature « indicator flip »).
 *
 * Contour ink qui se trace en 0,8 s (24 images, ease-out-expo), liquide à
 * ménisque courbé teinté glass, reflet vertical blanc 20 % + ellipse de
 * bord (matière verrerie — jamais un halo), graduations en support. Une
 * goutte tombe avant le basculement, puis la teinte bascule vers le magenta
 * sur `flipFrames` images : le magenta ne marque QUE le changement.
 *
 * Les couleurs d'écran suivent le vrai indicateur — ajuster colorFrom /
 * colorTo selon le réactif réel.
 */
export const IndicatorVial: React.FC<{
  /** Largeur du bécher (px) — la hauteur suit le viewBox 260×320 */
  width?: number;
  /** Délai d'entrée en images */
  delay?: number;
  /** Niveau de remplissage (0-1) */
  fill?: number;
  /** Image du basculement de teinte (local) */
  flipAt?: number;
  /** Durée de la bascule en images */
  flipFrames?: number;
  /** Teinte initiale du liquide (le réactif réel) */
  colorFrom?: string;
  /** Teinte finale (indicateur magenta) */
  colorTo?: string;
  /** Goutte qui tombe avant le basculement */
  showDrop?: boolean;
  /** Nombre de traits de graduation */
  scaleTicks?: number;
  /** Légende sous le bécher */
  caption?: string;
}> = ({
  width = 260,
  delay = 0,
  fill = 0.55,
  flipAt = 60,
  flipFrames,
  colorFrom,
  colorTo,
  showDrop = true,
  scaleTicks = 5,
  caption,
}) => {
  const frame = useCurrentFrame();
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;
  const sig = SCIENCE_LAB.motion.signatureFrames;
  const duration = flipFrames ?? sig.hueTween;
  const from = colorFrom ?? C.glass;
  const to = colorTo ?? C.accent;

  // Contour qui se trace — 0,8 s ease-out-expo
  const draw = interpolate(frame - delay, [0, sig.apparatusDraw], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });
  const liquidIn = interpolate(
    frame - delay - sig.apparatusDraw,
    [0, sig.labelFade],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  // Géométrie du vaisseau (viewBox 260×320)
  const wallL = 53;
  const wallR = 207;
  const floor = 289;
  const ceiling = 60;
  const level = floor - fill * (floor - ceiling);
  const liquidColor = interpolateColors(
    Math.min(Math.max(frame, flipAt), flipAt + duration),
    [flipAt, flipAt + duration],
    [from, to],
  );

  // Goutte : tombe vers le ménisque juste avant le basculement
  const dropStart = flipAt - sig.dropFall;
  const dropVisible = showDrop && frame >= dropStart && frame < flipAt;
  const dropY = interpolate(frame, [dropStart, flipAt], [8, level], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

  const ticks = Array.from({ length: scaleTicks }, (_, i) => {
    const y = 96 + i * 34;
    const isTarget = i === Math.floor(scaleTicks / 2);
    return { y, x1: isTarget ? 178 : 190 };
  });

  return (
    <div style={{ direction: "ltr", textAlign: "center" }}>
      <svg
        width={width}
        height={(width * 320) / 260}
        viewBox="0 0 260 320"
        style={{ display: "block", overflow: "visible" }}
      >
        <defs>
          <clipPath id="vessel-inner">
            <path d={`M${wallL},${ceiling} L${wallL},${floor - 22} Q${wallL},${floor} ${wallL + 22},${floor} L${wallR - 22},${floor} Q${wallR},${floor} ${wallR},${floor - 22} L${wallR},${ceiling} Z`} />
          </clipPath>
        </defs>

        {/* Vaisseau : fond blanc plat + contour ink tracé */}
        <path
          d={`M${wallL},${ceiling} L${wallL},${floor - 22} Q${wallL},${floor} ${wallL + 22},${floor} L${wallR - 22},${floor} Q${wallR},${floor} ${wallR},${floor - 22} L${wallR},${ceiling}`}
          fill={C.surface.raised}
          stroke={C.ink}
          strokeWidth={3.5}
          strokeLinecap="round"
          pathLength={100}
          strokeDasharray={100}
          strokeDashoffset={100 * (1 - draw)}
        />
        {/* ellipse de bord (matière verrerie) */}
        <ellipse
          cx={130}
          cy={ceiling}
          rx={77}
          ry={9}
          fill="none"
          stroke={C.ink}
          strokeWidth={3.5}
          pathLength={100}
          strokeDasharray={100}
          strokeDashoffset={100 * (1 - draw)}
        />

        {/* Liquide + ménisque courbé */}
        <g clipPath="url(#vessel-inner)" opacity={liquidIn}>
          <rect x={wallL} y={level} width={wallR - wallL} height={floor - level} fill={liquidColor} />
          <ellipse cx={130} cy={level} rx={(wallR - wallL) / 2} ry={7} fill={liquidColor} />
        </g>

        {/* Reflet vertical — streak plat blanc 20 % (jamais un halo) */}
        <rect
          x={74}
          y={80}
          width={C.highlight.streakWidth}
          height={170}
          rx={3}
          fill={alpha(C.highlight.streak, C.highlight.streakOpacity)}
          opacity={liquidIn}
        />

        {/* Graduations — traits de support, le trait cible plus long */}
        <g opacity={draw}>
          {ticks.map((t, i) => (
            <line
              key={i}
              x1={t.x1}
              y1={t.y}
              x2={206}
              y2={t.y}
              stroke={C.support}
              strokeWidth={2}
              strokeLinecap="round"
            />
          ))}
        </g>

        {/* Goutte avant le virage */}
        {dropVisible ? <circle cx={130} cy={dropY} r={7} fill={from} stroke={C.ink} strokeWidth={1.5} /> : null}
      </svg>
      {caption ? (
        <div
          style={{
            fontFamily: F.label,
            fontWeight: 700,
            fontSize: SCIENCE_LAB.sizes.label,
            color: C.ink,
            marginTop: 12,
            opacity: liquidIn,
          }}
        >
          {caption}
        </div>
      ) : null}
    </div>
  );
};
