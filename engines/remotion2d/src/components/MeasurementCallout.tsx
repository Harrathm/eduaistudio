import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { EASING, SCIENCE_LAB } from "../theme";
import { TypewriterText } from "./TypewriterText";

/**
 * MeasurementCallout — appel de mesure du profil Science Lab.
 *
 * Un crochet se trace (0,3 s ease-out-expo) du ménisque au trait de
 * graduation, puis la valeur s'écrit caractère par caractère avec ses
 * chiffres significatifs intacts (« 25.0 mL »). La légende arrive en fondu
 * après la valeur. Aucune ombre ni halo — filets plats uniquement.
 *
 * x = position verticale du crochet (px dans le conteneur), top/bottom =
 * bornes haute et basse du crochet (px).
 */
export const MeasurementCallout: React.FC<{
  /** Position horizontale du crochet (px) */
  x: number;
  /** Bornes verticales du crochet (px) — du ménisque au trait */
  top: number;
  bottom: number;
  /** Valeur avec unité et significatifs corrects (« 25.0 mL ») */
  value: string;
  /** Légende sous la valeur (« volume mesuré ») */
  caption?: string;
  /** Côté de l'appareillage par rapport au crochet */
  side?: "right" | "left";
  /** Délai d'entrée en images */
  delay?: number;
}> = ({ x, top, bottom, value, caption, side = "right", delay = 0 }) => {
  const frame = useCurrentFrame();
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;
  const sig = SCIENCE_LAB.motion.signatureFrames;
  const H = Math.max(bottom - top, 24);
  const isRight = side === "right";

  const draw = interpolate(frame - delay, [0, sig.leaderLineDraw], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: EASING,
  });
  const captionIn = interpolate(
    frame - delay - sig.leaderLineDraw - sig.valueTyping * value.length,
    [0, sig.labelFade],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  // Crochet : retour horizontal haut + ligne verticale + retour bas
  const W = 44;
  const path = isRight
    ? `M26,1 L40,1 L40,${H - 1} L26,${H - 1}`
    : `M18,1 L4,1 L4,${H - 1} L18,${H - 1}`;
  const totalLen = 14 * 2 + (H - 2);

  return (
    <div style={{ position: "absolute", left: x, top, direction: "ltr" }}>
      <svg
        width={W}
        height={H}
        style={{ position: "absolute", top: 0, left: isRight ? 0 : -W, overflow: "visible" }}
      >
        <path
          d={path}
          fill="none"
          stroke={C.support}
          strokeWidth={2}
          strokeLinecap="round"
          strokeLinejoin="round"
          strokeDasharray={totalLen * 1.02}
          strokeDashoffset={totalLen * 1.02 * (1 - draw)}
        />
      </svg>
      {/* Valeur qui s'écrit — Atkinson 700, chiffres significatifs intacts */}
      <div
        style={{
          position: "absolute",
          top: H / 2,
          transform: "translateY(-50%)",
          width: "max-content",
          ...(isRight ? { left: W + 10 } : { right: W + 10 }),
        }}
      >
        <TypewriterText
          text={value}
          delay={delay + sig.leaderLineDraw}
          framesPerChar={sig.valueTyping}
          size={SCIENCE_LAB.sizes.label}
          color={C.ink}
          weight={700}
          dir="ltr"
          align={isRight ? "left" : "right"}
          style={{ fontFamily: F.label }}
        />
        {caption ? (
          <div
            style={{
              fontFamily: F.body,
              fontWeight: 400,
              fontSize: Math.round(SCIENCE_LAB.sizes.label * 0.66),
              color: C.support,
              opacity: captionIn,
              textAlign: isRight ? "left" : "right",
              marginTop: 2,
            }}
          >
            {caption}
          </div>
        ) : null}
      </div>
    </div>
  );
};
