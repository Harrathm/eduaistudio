import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { EASING, SCIENCE_LAB, slAtom } from "../theme";

/** Atome du dessin moléculaire — coordonnées en espace -100..100 */
export type LabAtom = {
  /** Symbole CPK (C, H, O, N, S, Cl, P…) */
  el: string;
  x: number;
  y: number;
};

/** Liaison entre deux indices d'atomes */
export type LabBond = {
  a: number;
  b: number;
  /** Ordre de liaison (1 simple, 2 double, 3 triple) */
  order?: 1 | 2 | 3;
};

/**
 * MoleculeInset — inset circulaire ball-and-stick du profil Science Lab.
 *
 * Cercle de 360 px (défaut) avec molécule en projection orthographique qui
 * tourne sur y (20-30 °/s) : les positions x se projettent par cos(θ) alors
 * que les sphères restent rondes — approximation SVG du rendu three.js, sans
 * dépendance. Bâtons à 0,24 du diamètre d'atome, couleurs CPK strictes et
 * constantes (contenu, pas palette). Fond blanc plat + filet support — ni
 * verre dépoli, ni ombre.
 */
export const MoleculeInset: React.FC<{
  atoms: LabAtom[];
  bonds: LabBond[];
  /** Diamètre du cercle (px) */
  size?: number;
  /** Vitesse de rotation y (°/s) — style 20-30 */
  spinDegPerSec?: number;
  /** Rayon d'atome en unités du schéma */
  atomRadius?: number;
  /** Délai d'entrée en images */
  delay?: number;
  /** Symboles element au centre des balles */
  showSymbols?: boolean;
  /** Légende sous le cercle */
  caption?: string;
}> = ({
  atoms,
  bonds,
  size = 360,
  spinDegPerSec = 25,
  atomRadius = 22,
  delay = 0,
  showSymbols = true,
  caption,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;
  const sig = SCIENCE_LAB.motion.signatureFrames;

  const local = Math.max(0, frame - delay);
  const angle = ((local / fps) * spinDegPerSec * Math.PI) / 180;
  const sx = Math.cos(angle);

  const opacity = interpolate(local, [0, sig.labelFade], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const scale = interpolate(local, [0, sig.leaderLineDraw], [0.97, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });

  const proj = (a: LabAtom) => ({ cx: a.x * sx, cy: a.y });
  const stickW = atomRadius * 2 * 0.24;
  const inner = size * 0.86;

  return (
    <div style={{ direction: "ltr", textAlign: "center", opacity, transform: `scale(${scale})` }}>
      <div
        style={{
          width: size,
          height: size,
          borderRadius: "50%",
          background: C.surface.raised,
          border: `1.5px solid ${C.support}`,
          overflow: "hidden",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <svg width={inner} height={inner} viewBox="-115 -115 230 230">
          {/* Liaisons d'abord — les balles recouvrent les bâtons */}
          {bonds.map((b, i) => {
            const p1 = proj(atoms[b.a]);
            const p2 = proj(atoms[b.b]);
            const order = b.order ?? 1;
            const dx = p2.cx - p1.cx;
            const dy = p2.cy - p1.cy;
            const len = Math.hypot(dx, dy) || 1;
            const nx = (-dy / len) * 4.5;
            const ny = (dx / len) * 4.5;
            const lines =
              order === 1
                ? [[p1.cx, p1.cy, p2.cx, p2.cy]]
                : order === 2
                  ? [
                      [p1.cx + nx, p1.cy + ny, p2.cx + nx, p2.cy + ny],
                      [p1.cx - nx, p1.cy - ny, p2.cx - nx, p2.cy - ny],
                    ]
                  : [
                      [p1.cx, p1.cy, p2.cx, p2.cy],
                      [p1.cx + nx, p1.cy + ny, p2.cx + nx, p2.cy + ny],
                      [p1.cx - nx, p1.cy - ny, p2.cx - nx, p2.cy - ny],
                    ];
            return lines.map((l, j) => (
              <line
                key={`${i}-${j}`}
                x1={l[0]}
                y1={l[1]}
                x2={l[2]}
                y2={l[3]}
                stroke={C.cpk.stick}
                strokeWidth={stickW}
                strokeLinecap="round"
              />
            ));
          })}
          {/* Balles CPK — sphères rondes même en rotation */}
          {atoms.map((a, i) => {
            const p = proj(a);
            const fill = slAtom(a.el);
            const isLight = a.el === "H";
            return (
              <g key={i}>
                <circle
                  cx={p.cx}
                  cy={p.cy}
                  r={atomRadius}
                  fill={fill}
                  stroke={isLight ? C.ink : "none"}
                  strokeWidth={isLight ? 1.5 : 0}
                />
                {showSymbols ? (
                  <text
                    x={p.cx}
                    y={p.cy + atomRadius * 0.34}
                    textAnchor="middle"
                    fontFamily={F.label}
                    fontWeight={700}
                    fontSize={atomRadius * 0.9}
                    fill={isLight ? C.ink : C.text.onAccent}
                  >
                    {a.el}
                  </text>
                ) : null}
              </g>
            );
          })}
        </svg>
      </div>
      {caption ? (
        <div
          style={{
            fontFamily: F.label,
            fontWeight: 700,
            fontSize: SCIENCE_LAB.sizes.label,
            color: C.ink,
            marginTop: 12,
          }}
        >
          {caption}
        </div>
      ) : null}
    </div>
  );
};
