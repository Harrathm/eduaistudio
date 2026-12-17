import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { DUR, EASING, STAGGER } from "../theme";

/**
 * StaggerReveal — révèle une liste d'éléments en cascade (stagger officiel).
 * Chaque enfant entre avec fondu + glissement, posé une seule fois (pas de
 * rebond, pas de boucle). Idéal pour listes d'étapes, puces, cartes.
 */
export type StaggerDirection = "up" | "down" | "left" | "right";

export const StaggerReveal: React.FC<{
  children: React.ReactNode;
  /** délai initial en images */
  delay?: number;
  /** écart entre deux éléments (images) — défaut: STAGGER du thème */
  stagger?: number;
  /** durée d'entrée par élément (images) */
  duration?: number;
  /** sens du glissement */
  direction?: StaggerDirection;
  /** amplitude (px) */
  distance?: number;
  /** espacement entre éléments (px) */
  gap?: number;
  /** disposition */
  layout?: "column" | "row";
  /** style du conteneur */
  style?: React.CSSProperties;
}> = ({
  children,
  delay = 0,
  stagger = STAGGER,
  duration = DUR.medium,
  direction = "up",
  distance = 28,
  gap = 16,
  layout = "column",
  style,
}) => {
  const frame = useCurrentFrame();
  const items = React.Children.toArray(children);

  return (
    <div
      style={{
        display: "flex",
        flexDirection: layout,
        gap,
        ...style,
      }}
    >
      {items.map((child, i) => {
        const local = frame - delay - i * stagger;
        const p = interpolate(local, [0, duration], [0, 1], {
          easing: EASING,
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        });
        const offset = (1 - p) * distance;
        const x =
          direction === "left" ? offset : direction === "right" ? -offset : 0;
        const y =
          direction === "up" ? offset : direction === "down" ? -offset : 0;
        return (
          <div
            key={(child as React.ReactElement)?.key ?? i}
            style={{
              opacity: p,
              transform: `translate3d(${x}px, ${y}px, 0)`,
            }}
          >
            {child}
          </div>
        );
      })}
    </div>
  );
};
