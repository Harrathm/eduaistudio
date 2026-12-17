import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../theme";

/**
 * LeaderLabel — label nu du profil Science Lab sur ligne de rappel tracée.
 *
 * Contrairement à DiagramLabel (charte navy, carte PANEL), ce composant suit
 * le langage motionforge : point d'ancrage → ligne de rappel qui se trace en
 * 0,3 s (9 images, ease-out-expo) → texte qui se fane en 0,2 s (6 images),
 * jamais de carte, ni ombre, ni halo. `active` colore tout en magenta —
 * réservé à la chose qui change maintenant (règle du profil).
 *
 * x,y en % de la conteneur ; maximum cinq labels par écran.
 */
export const LeaderLabel: React.FC<{
  /** Position horizontale du point d'ancrage (%, depuis la gauche) */
  x: number;
  /** Position verticale du point d'ancrage (%, depuis le haut) */
  y: number;
  text: string;
  /** Sous-ligne (terme français/technique) */
  term?: string;
  /** Côté où s'ouvre le label par rapport à l'ancrage */
  side?: "right" | "left";
  /** Longueur totale de la ligne de rappel (px) */
  length?: number;
  /** Délai d'entrée en images */
  delay?: number;
  /** true = la chose qui change maintenant (magenta a100) */
  active?: boolean;
  /** Taille du texte (px) — défaut taille label du profil */
  size?: number;
}> = ({ x, y, text, term, side = "right", length = 160, delay = 0, active = false, size }) => {
  const frame = useCurrentFrame();
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;
  const sig = SCIENCE_LAB.motion.signatureFrames;
  const fontSize = size ?? SCIENCE_LAB.sizes.label;
  const lineColor = active ? C.accent : C.support;
  const dotColor = active ? C.accent : C.ink;

  const draw = interpolate(frame - delay, [0, sig.leaderLineDraw], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });
  const textIn = interpolate(
    frame - delay - sig.leaderLineDraw,
    [0, sig.labelFade],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  // Géométrie : ancien (bas) → biais → segment horizontal (haut)
  const H = 44;
  const segY = 12;
  const anchorY = 42;
  const isRight = side === "right";
  const points = isRight
    ? `2,${anchorY} ${2 + length * 0.4},${segY} ${length + 2},${segY}`
    : `${length + 2},${anchorY} ${2 + length * 0.6},${segY} ${2},${segY}`;
  const totalLen = (Math.hypot(length * 0.4, anchorY - segY) + length * 0.6) * 1.02;

  return (
    <div style={{ position: "absolute", left: `${x}%`, top: `${y}%`, direction: "ltr" }}>
      {/* Point d'ancrage sur l'appareillage */}
      <div
        style={{
          position: "absolute",
          width: 8,
          height: 8,
          marginLeft: -4,
          marginTop: -4,
          borderRadius: "50%",
          backgroundColor: dotColor,
        }}
      />
      {/* Ligne de rappel — tracée ease-out-expo en 0,3 s */}
      <svg
        width={length + 4}
        height={H}
        style={{
          position: "absolute",
          top: -H,
          left: isRight ? 0 : -(length + 4),
          overflow: "visible",
        }}
      >
        <polyline
          points={points}
          fill="none"
          stroke={lineColor}
          strokeWidth={2}
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeDasharray={totalLen}
          strokeDashoffset={totalLen * (1 - draw)}
        />
      </svg>
      {/* Label nu — Atkinson 700, sans carte ni ombre */}
      <div
        style={{
          position: "absolute",
          top: -(H - segY),
          transform: "translateY(-50%)",
          ...(isRight ? { left: length + 12 } : { right: length + 12 }),
          opacity: textIn,
        }}
      >
        <div
          style={{
            fontFamily: F.label,
            fontWeight: 700,
            fontSize,
            color: C.ink,
            lineHeight: 1.2,
            whiteSpace: "nowrap",
          }}
        >
          {text}
        </div>
        {term ? (
          <div
            style={{
              fontFamily: F.body,
              fontWeight: 400,
              fontSize: Math.round(fontSize * 0.66),
              color: active ? C.accent : C.support,
              marginTop: 2,
              whiteSpace: "nowrap",
            }}
          >
            {term}
          </div>
        ) : null}
      </div>
    </div>
  );
};
