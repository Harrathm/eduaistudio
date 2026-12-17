import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import type { CSSProperties } from "react";
import { COLORS, DUR, EASING, STAGGER, alpha } from "../theme";

/**
 * Circuit — tracé lumineux nœud par nœud (motif « circuit » du langage visuel
 * design v2, réservé au plan 1 — générique d'ouverture).
 *
 * Un polyligne SVG plat est dessiné en ease-out-expo puis ses nœuds s'activent
 * séquentiellement avec l'écart officiel (STAGGER = 6 images). Le dernier
 * nœud prend la couleur d'accent (Orange 100 par défaut) — p. ex. posé sur la
 * coiffe de diplômé en introduction. Sans halo, sans pulsation, sans
 * dégradé (anti-slop v3.8). Toutes les couleurs viennent du thème
 * (COLORS / alpha) ; jamais de valeur brute.
 *
 * Le composant retourne un `<svg>` dimensionné par `width`/`height` et calé
 * par `viewBox` ; le parent le place où il veut (position absolue dans un
 * conteneur relatif, ou slot `texture` de SceneShell).
 */
export const Circuit: React.FC<{
  /** Points du tracé (x, y dans l'espace `viewBox`). Le polyligne les relie. */
  points: ReadonlyArray<{ x: number; y: number }>;
  /** Largeur d'affichage du SVG (px) */
  width?: number;
  /** Hauteur d'affichage du SVG (px) */
  height?: number;
  /** viewBox du SVG (défaut : calé automatiquement sur width × height) */
  viewBox?: string;
  /** Image de début du dessin du tracé */
  delay?: number;
  /** Durée du dessin du tracé en images (ease-out-expo) */
  drawDuration?: number;
  /** Écart entre l'activation de deux nœuds consécutifs (images) */
  nodeStagger?: number;
  /** Rayon des nœuds (px dans l'espace viewBox) */
  nodeRadius?: number;
  /** Couleur du tracé allumé et des nœuds allumés — thème uniquement */
  color?: string;
  /** Couleur du dernier nœud (actif) — thème uniquement, défaut Orange 100 */
  activeColor?: string;
  /** Style CSS supplémentaire appliqué au SVG (positionnement, etc.) */
  style?: CSSProperties;
}> = ({
  points,
  width = 760,
  height = 260,
  viewBox,
  delay = 6,
  drawDuration = 24,
  nodeStagger = STAGGER,
  nodeRadius = 7,
  color = COLORS.text.primary,
  activeColor = COLORS.brand.primary,
  style,
}) => {
  if (points.length < 2) return null;
  const frame = useCurrentFrame();
  const lastIndex = points.length - 1;

  const view = viewBox ?? `0 0 ${width} ${height}`;

  // Polyligne à travers les points
  const d = points
    .map(({ x, y }, i) =>
      i === 0 ? `M ${x.toFixed(1)} ${y.toFixed(1)}` : `L ${x.toFixed(1)} ${y.toFixed(1)}`,
    )
    .join(" ");

  // Tracé fantôme permanent (trame sous-jacente discrète)
  const trailOpacity = alpha(color, 0.25);

  // Dessin progressif du tracé : stroke-dashoffset ramène le trait à découvert
  const drawP = interpolate(frame, [delay, delay + drawDuration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const dashOffset = interpolate(drawP, [0, 1], [4000, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  // Activation d'un nœud : apparition + échelle, ease-out-expo
  const nodeP = (i: number) => {
    const at = delay + i * nodeStagger;
    return interpolate(frame, [at, at + DUR.micro], [0, 1], {
      easing: EASING,
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
    });
  };

  return (
    <svg
      width={width}
      height={height}
      viewBox={view}
      style={{ display: "block", ...style }}
      aria-hidden
    >
      {/* Tracé sous-jacent, toujours présent, très discret */}
      <path
        d={d}
        fill="none"
        stroke={trailOpacity}
        strokeWidth={3}
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      {/* Tracé qui s'illumine ease-out-expo */}
      <path
        d={d}
        fill="none"
        stroke={color}
        strokeWidth={3}
        strokeLinecap="round"
        strokeLinejoin="round"
        strokeDasharray="4000 4000"
        strokeDashoffset={dashOffset}
      />
      {/* Nœuds : fantôme permanent + allumage séquentiel */}
      {points.map(({ x, y }, i) => {
        const isLast = i === lastIndex;
        const fill = isLast ? activeColor : color;
        const p = nodeP(i);
        const scale = interpolate(p, [0, 1], [0.3, 1], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        return (
          <g key={i}>
            <circle
              cx={x}
              cy={y}
              r={nodeRadius}
              fill={alpha(color, 0.35)}
              pointerEvents="none"
            />
            <circle
              cx={x}
              cy={y}
              r={nodeRadius}
              fill={fill}
              opacity={p}
              style={{ transform: `scale(${scale})`, transformOrigin: "center" }}
              pointerEvents="none"
            />
          </g>
        );
      })}
    </svg>
  );
};
