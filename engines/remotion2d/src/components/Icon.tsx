import React from "react";
import { interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, SPRING} from "../theme";

/**
 * Icon — يعرض أيقونة من مكتبة assets/icons بتقنية القناع اللوني (mask)
 * فيتيح تلوين أيقونات SVG الجاهزة بأي لون من الثيم.
 * أسماء الأيقونات: راجع assets/icons/ICONS.md
 */
export const Icon: React.FC<{
  /** اسم الملف دون .svg مثل: dna أو testis أو arrow-left */
  name: string;
  size?: number;
  color?: string;
  /** تأخير الظهور بالإطارات */
  delay?: number;
  /** تعطيل أنيميشن الظهور */
  static?: boolean;
  style?: React.CSSProperties;
}> = ({ name, size = 48, color = COLORS.text.primary, delay = 0, static: isStatic = false, style }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const pop = spring({
    frame: frame - delay,
    fps,
    config: { ...SPRING, stiffness: 260, mass: 0.5 },
  });
  const scale = isStatic ? 1 : Math.max(pop, 0.0001);
  const opacity = isStatic ? 1 : interpolate(pop, [0, 0.6], [0, 1]);

  const url = `url("${staticFile(`assets/icons/${name}.svg`)}")`;

  return (
    <div
      aria-label={name}
      style={{
        width: size,
        height: size,
        backgroundColor: color,
        WebkitMaskImage: url,
        maskImage: url,
        WebkitMaskSize: "contain",
        maskSize: "contain",
        WebkitMaskRepeat: "no-repeat",
        maskRepeat: "no-repeat",
        WebkitMaskPosition: "center",
        maskPosition: "center",
        transform: `scale(${scale})`,
        opacity,
        flexShrink: 0,
        ...style,
      }}
    />
  );
};
