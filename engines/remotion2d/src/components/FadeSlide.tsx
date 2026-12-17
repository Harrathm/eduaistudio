import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { DUR, EASING } from "../theme";

/**
 * FadeSlide — effet d'entrée réutilisable : fondu + glissement, pose nette.
 * Un seul mouvement (ease-out-expo), sans rebond ni boucle — v3.8 anti-slop.
 * À utiliser pour faire entrer un bloc, une carte ou un groupe d'éléments.
 */
export type SlideDirection = "up" | "down" | "left" | "right";

export const FadeSlide: React.FC<{
  children: React.ReactNode;
  /** délai en images avant le début */
  delay?: number;
  /** durée de l'entrée en images */
  duration?: number;
  /** sens du glissement d'entrée */
  direction?: SlideDirection;
  /** amplitude du glissement (px) */
  distance?: number;
  /** style additionnel sur le conteneur */
  style?: React.CSSProperties;
}> = ({
  children,
  delay = 0,
  duration = DUR.medium,
  direction = "up",
  distance = 36,
  style,
}) => {
  const frame = useCurrentFrame();
  const local = frame - delay;

  const p = interpolate(local, [0, duration], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const offset = (1 - p) * distance;
  const x =
    direction === "left" ? offset : direction === "right" ? -offset : 0;
  const y = direction === "up" ? offset : direction === "down" ? -offset : 0;

  return (
    <div
      style={{
        opacity: p,
        transform: `translate3d(${x}px, ${y}px, 0)`,
        willChange: "transform, opacity",
        ...style,
      }}
    >
      {children}
    </div>
  );
};
