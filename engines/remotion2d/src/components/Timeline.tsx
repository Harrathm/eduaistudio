import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import {COLORS, DUR, FONTS, RADIUS, SPRING, STAGGER, TEXT_SIZES, alpha, domainColor} from "../theme";
import { Icon } from "./Icon";

/**
 * Timeline — محور زمني أفقي تتوالى عليه الأحداث، رأسه على اليمين افتراضياً
 * (اتجاه القراءة العربية)، وكل محطة نقطة تنبض مع بطاقة تتناوب فوق/تحت المحور.
 *
 * حالات الاستعمال المثالية (SVT):
 *   - مراحل تكوّن النطائف (0 → 64 يوماً)
 *   - الدورة الجنسية الشهرية (J1 → J28)
 *   - مراحل الاستجابة المناعية (التعرّف → التكاثر → الفعالية)
 *
 * قاعدة الحمل المعرفي: لا تتجاوز 6 محطات في مشهد واحد — أكثر من ذلك قسّمه.
 */
export const Timeline: React.FC<{
  /** المحطات مرتبة من الأقدم إلى الأحدث */
  events: {
    /** قيمة زمنية على المحور (يوم، ساعة...) — تُعرض كما هي بأرقام لاتينية */
    at: number;
    label: string;
    /** المصطلح الفرنسي يظهر أصغر تحت التسمية */
    term?: string;
    icon?: string;
    domain?: string;
  }[];
  /** قيمة المحور عند البداية — الافتراضي: at أول حدث */
  from?: number;
  /** قيمة المحور عند النهاية — الافتراضي: at آخر حدث */
  to?: number;
  /** وحدة الزمن المعروضة بجانب القيمة: «يوم»، «يوم من الدورة»... */
  unit?: string;
  /** نطاق تلوين المحور — المحطة قد تتجاوزه بلون نطاقها الخاص */
  domain?: string;
  width?: number;
  delay?: number;
  /** اتجاه سيل الزمن: rtl البداية يمين (الافتراضي) */
  dir?: "rtl" | "ltr";
}> = ({
  events,
  from,
  to,
  unit,
  domain,
  width = 1440,
  delay = 0,
  dir = "rtl",
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const axisColor = domainColor(domain);

  if (events.length === 0) return null;

  const start = from ?? events[0].at;
  const end = to ?? events[events.length - 1].at;
  const span = end - start || 1;

  // هوامش أمان على الطرفين حتى لا تلامس بطاقة أول/آخر محطة حافة الإطار
  const pad = 100;

  // نسبة الموقع على المحور 0..1 (0 = طرف البداية)
  const pos = (at: number) => (at - start) / span;
  // إحداثي x بالبكسل — في rtl تنطلق المحطات من اليمين
  const x = (at: number) =>
    dir === "rtl"
      ? width - (pad + pos(at) * (width - 2 * pad))
      : pad + pos(at) * (width - 2 * pad);

  // المحور يُرسم تدريجياً ثم رأسه ينبثق
  const axisDraw = interpolate(frame - delay, [0, DUR.medium], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const headPop = spring({
    frame: frame - delay - DUR.medium,
    fps,
    config: { ...SPRING, stiffness: 300, mass: 0.4 },
  });

  const axisEndX =
    dir === "rtl"
      ? width - pad - axisDraw * (width - 2 * pad)
      : pad + axisDraw * (width - 2 * pad);
  const axisStartX = dir === "rtl" ? width - pad : pad;

  return (
    <div
      style={{
        position: "relative",
        width,
        height: 500,
        direction: "rtl",
        fontFamily: FONTS.body,
      }}
    >
      {/* المحور + رأس السهم */}
      <svg width={width} height={500} style={{ position: "absolute", inset: 0 }}>
        <line
          x1={axisStartX}
          y1={250}
          x2={axisEndX}
          y2={250}
          stroke={axisColor}
          strokeWidth={5}
          strokeLinecap="round"
          opacity={0.9}
        />
        {headPop > 0.01 ? (
          <polygon
            points={
              dir === "rtl"
                ? `${axisEndX - 34 * headPop},${250 - 19 * headPop} ${axisEndX - 34 * headPop},${250 + 19 * headPop} ${axisEndX + 8 * headPop},${250}`
                : `${axisEndX + 34 * headPop},${250 - 19 * headPop} ${axisEndX + 34 * headPop},${250 + 19 * headPop} ${axisEndX - 8 * headPop},${250}`
            }
            fill={axisColor}
          />
        ) : null}
      </svg>

      {/* المحطات */}
      {events.slice(0, 6).map((ev, i) => {
        const dotPop = spring({
          frame: frame - delay - DUR.short - i * STAGGER * 3,
          fps,
          config: { ...SPRING, stiffness: 300, mass: 0.4 },
        });
        const cardIn = spring({
          frame: frame - delay - DUR.short - i * STAGGER * 3 - DUR.micro,
          fps,
          config: SPRING,
        });
        const accent = domainColor(ev.domain ?? domain);
        const up = i % 2 === 0; // تناوب فوق/تحت
        const px = x(ev.at);

        return (
          <div key={i} style={{ position: "absolute", left: px, top: 250, transform: "translateX(-50%)" }}>
            {/* النقطة — تظهر مرة وتبقى ثابتة (v3.8: لا نبض ولا هالة) */}
            <div
              style={{
                width: 22,
                height: 22,
                borderRadius: "50%",
                background: accent,
                transform: `scale(${Math.max(dotPop, 0.001)})`,
              }}
            />
            {/* الساق الواصلة */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: up ? -86 : 11,
                width: 2,
                height: 76 * Math.max(dotPop, 0.001),
                background: alpha(accent, 0.7),
                transform: "translateX(-50%)",
              }}
            />
            {/* البطاقة */}
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: up ? -214 : 40,
                transform: `translateX(-50%) translateY(${(1 - cardIn) * 26}px)`,
                opacity: Math.min(cardIn * 1.4, 1),
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: 6,
                minWidth: 200,
                maxWidth: 240,
                padding: "16px 20px",
                borderRadius: RADIUS.m,
                background: COLORS.panel.fill,
                border: `1.5px solid ${accent}44`,
              }}
            >
              {ev.icon ? <Icon name={ev.icon} size={40} color={accent} static delay={0} /> : null}
              <div
                style={{
                  fontFamily: FONTS.heading,
                  fontWeight: 700,
                  fontSize: TEXT_SIZES.chip,
                  color: COLORS.text.primary,
                  textAlign: "center",
                }}
              >
                {ev.label}
              </div>
              {ev.term ? (
                <div style={{ fontSize: 22, color: COLORS.text.muted, direction: "ltr" }}>
                  {ev.term}
                </div>
              ) : null}
              <div
                style={{
                  fontSize: 22,
                  fontWeight: 700,
                  color: accent,
                  background: `${accent}1c`,
                  borderRadius: RADIUS.pill,
                  padding: "2px 14px",
                  direction: "ltr",
                }}
              >
                {ev.at}
                {unit ? ` ${unit}` : ""}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
};
