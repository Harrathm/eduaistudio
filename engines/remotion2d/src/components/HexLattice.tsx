import React, { useId } from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import {COLORS, DUR, EASING, alpha} from "../theme";

/**
 * HexLattice — trame hexagonale de fond (motif « hexLattice » du langage visuel
 * design v2, réservé au plan 01 — générique d'ouverture).
 *
 * Filet vectoriel pur : hexagones réguliers tracés à plat, sans halo, sans
 * dégradé, sans ombre (charte 2026 · anti-slop v3.8). L'opacité est plafonnée à
 * 15 % : la trame signe le fond sans jamais concurrencer le texte.
 * Elle se pose en fondu puis s'efface — durées réglables par props (le
 * storyboard du générique l'efface en 18 images).
 *
 * Placement : slot `texture` de SceneShell (plein cadre, au-dessus du navy et
 * sous le contenu) — ou en premier enfant d'un AbsoluteFill.
 */
export const HexLattice: React.FC<{
  /** rayon de l'hexagone en px (pilote l'échelle du motif) */
  radius?: number;
  /** couleur du filet — depuis le thème uniquement */
  color?: string;
  /** opacité maximale : la charte plafonne la trame à 0.15 */
  maxOpacity?: number;
  /** épaisseur du filet en px */
  strokeWidth?: number;
  /** image d'apparition */
  fadeInAt?: number;
  /** durée d'apparition en images */
  fadeInFrames?: number;
  /** image de début d'effacement */
  fadeOutAt?: number;
  /** durée d'effacement en images */
  fadeOutFrames?: number;
}> = ({
  radius = 54,
  color = COLORS.text.primary,
  maxOpacity = 0.15,
  strokeWidth = 1.5,
  fadeInAt = 0,
  fadeInFrames = DUR.micro,
  fadeOutAt = DUR.short,
  fadeOutFrames = 18,
}) => {
  const frame = useCurrentFrame();
  // useId contient des « : » — interdits dans un identifiant SVG référencé par url(#…)
  const patternId = `hexlattice-${useId().replace(/:/g, "")}`;

  const inT = interpolate(frame, [fadeInAt, fadeInAt + fadeInFrames], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const outT = interpolate(frame, [fadeOutAt, fadeOutAt + fadeOutFrames], [1, 0], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const t = Math.min(inT, outT);

  // Hexagones « à plat » : colonnes espacées de 1.5 R, lignes de √3 R,
  // colonnes impaires décalées d'une demi-hauteur. La tuile (2 colonnes × 1 rang)
  // contient un hexagone centré + ses quatre compléments de bord : le pavage est
  // continu, sans joint visible.
  const R = radius;
  const tileW = 3 * R;
  const tileH = Math.sqrt(3) * R;
  const centers: Array<[number, number]> = [
    [0, 0],
    [tileW, 0],
    [0, tileH],
    [tileW, tileH],
    [tileW / 2, tileH / 2],
  ];
  const hexPoints = (cx: number, cy: number) =>
    [0, 60, 120, 180, 240, 300]
      .map((deg) => {
        const a = (deg * Math.PI) / 180;
        return `${(cx + R * Math.cos(a)).toFixed(2)},${(cy + R * Math.sin(a)).toFixed(2)}`;
      })
      .join(" ");

  return (
    <AbsoluteFill style={{ opacity: t, pointerEvents: "none" }} aria-hidden>
      <svg width="100%" height="100%" style={{ display: "block" }}>
        <defs>
          <pattern id={patternId} width={tileW} height={tileH} patternUnits="userSpaceOnUse">
            {centers.map(([cx, cy], i) => (
              <polygon
                key={i}
                points={hexPoints(cx, cy)}
                fill="none"
                stroke={alpha(color, maxOpacity)}
                strokeWidth={strokeWidth}
                strokeLinejoin="round"
              />
            ))}
          </pattern>
        </defs>
        <rect width="100%" height="100%" fill={`url(#${patternId})`} />
      </svg>
    </AbsoluteFill>
  );
};
