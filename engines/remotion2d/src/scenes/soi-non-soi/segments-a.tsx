/**
 * مشاهد درس «الذات واللاذات» — الجزء الأول: S01 الجينيريك حتى S11 الزوج الصبغي 6.
 * كل الألوان من الثيم · ease-out-expo بلا ارتداد · stagger 6 إطارات · تكبير ≤ 110٪.
 */
import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame } from "remotion";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { CalloutBadge } from "../../components/CalloutBadge";
import { ChapterCard } from "../../components/ChapterCard";
import { DiagramLabel } from "../../components/DiagramLabel";
import { Icon } from "../../components/Icon";
import { KineticText } from "../../components/KineticText";
import { LowerThird } from "../../components/LowerThird";
import { SceneShell } from "../../components/SceneShell";
import { SmartArrow } from "../../components/SmartArrow";
import {COLORS, DUR, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, clampZoom} from "../../theme";
import { ChapterSweep, CellDisc, DividerNode, NodeDot, SceneFade, YAb, expo } from "./kit";
import { VOICE_WORDS } from "./voice-timings";

/* ============================================================ S01 — الجينيريك (≤ 90 إطاراً) */
export const GenIntro: React.FC = () => {
  const frame = useCurrentFrame();
  const STAG = 6;
  const traceT = expo(frame, 24, DUR.long);
  const logoT = expo(frame, 48, DUR.long);
  const tagT = expo(frame, 66, DUR.medium);
  // v3.8 anti-slop (noPulse): لا تنفّس — الشعار يهبط مرة ثم يبقى ثابتاً؛
  // أي حلقة جيبية على اللوغو كانت علامة «رندر AI» الأولى فحُذفت.

  // مسارات الدارة: زوايا 90° حصراً — تُرسم بالتتابع ثم يهبط الشعار الرسمي
  const traces = [
    "M 210 850 H 585 V 640 H 880",
    "M 1715 235 H 1345 V 445 H 1135",
    "M 285 205 H 655 V 385",
    "M 1640 865 H 1305 V 705 H 1085",
  ];
  const nodes: [number, number, number][] = [
    [880, 640, 0], [1135, 445, STAG], [655, 385, STAG * 2], [1085, 705, STAG * 3],
    [210, 850, STAG], [1715, 235, STAG * 2], [285, 205, STAG * 3], [1640, 865, STAG * 4],
  ];

  return (
    <SceneShell quiet showLogo={false} showProgress={false}>
      <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        {traces.map((d, i) => (
          <path
            key={i}
            d={d}
            fill="none"
            stroke={alpha(COLORS.neutral.blanc, 0.16)}
            strokeWidth={2.4}
            strokeLinecap="round"
            pathLength={1}
            strokeDasharray={1}
            strokeDashoffset={1 - interpolate(traceT * (0.75 + i * 0.09), [0, 1], [0, 1], {
              extrapolateLeft: "clamp", extrapolateRight: "clamp",
            })}
          />
        ))}
        {nodes.map(([x, y, d], i) => {
          const nt = expo(frame, d, DUR.short);
          return (
            <circle
              key={`n${i}`}
              cx={x} cy={y}
              r={9 * nt}
              fill={COLORS.brand.primary}
            />
          );
        })}
      </svg>

      <div
        style={{
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: SPACING.m,
          transform: `scale(${0.86 + 0.14 * logoT})`,
          opacity: logoT,
        }}
      >
        <Img
          src={staticFile("assets/brand/logo-white.png")}
          alt="EDUAI Learning"
          style={{ height: 290, width: "auto" }}
        />
        <div style={{ display: "flex", alignItems: "center", gap: SPACING.s, opacity: tagT }}>
          <NodeDot size={10} delay={70} />
          <span
            style={{
              fontFamily: FONTS.body,
              fontWeight: 500,
              fontSize: TEXT_SIZES.chip,
              color: COLORS.text.secondary,
              letterSpacing: "0.02em",
            }}
          >
            علوم الحياة والأرض
          </span>
        </div>
      </div>
    </SceneShell>
  );
};

/* ============================================================ S02 — سؤال الانطلاق */
export const HookQuestion: React.FC = () => (
  <SceneFade>
    <SceneShell domain="biology">
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l }}>
        <Icon name="droplets" size={110} color={COLORS.brand.primary} delay={6} />
        <AnimatedTitle
          title="لماذا يرفض جسمُك دماً غريباً وطعماً من متبرع؟"
          subtitle="قبل كل عملية نقل دم أو زرع أعضاء"
          domain="biology"
          delay={10}
          size={TEXT_SIZES.title}
        />
      </div>
      <LowerThird title="الذات واللاذات" subtitle="الرابعة علوم تجريبية — المناعة" icon="graduation-cap" delay={36} />
    </SceneShell>
  </SceneFade>
);

/* ============================================================ S03 — الواسمات على الغشاء */
export const MarkerZoom: React.FC = () => {
  const frame = useCurrentFrame();
  const zoom = clampZoom(1 + 0.09 * expo(frame, 0, 165));
  const r = 1150;
  const cx = 960;
  const cy = 2040;
  const markers: [number, number, number][] = [
    [-0.62, 24, 46], [-0.4, 34, 40], [-0.16, 30, 52], [0.1, 40, 58], [0.36, 34, 46],
  ];
  return (
    <SceneFade>
      <SceneShell domain="biology" quiet>
        <div style={{ position: "relative", width: "100%", height: "100%" }}>
          <AbsoluteFill
            style={{
              alignItems: "center",
              justifyContent: "flex-start",
              paddingTop: 120,
              zIndex: 5,
            }}
          >
            <AnimatedTitle
              title="سرُّ الجواب على سطح خلايانا"
              subtitle="جزيئات دقيقة تعرّف كل خلية أمام جهاز المناعة"
              domain="biology"
              delay={4}
              size={TEXT_SIZES.title - 8}
            />
          </AbsoluteFill>

          <div
            style={{
              position: "absolute",
              inset: 0,
              transform: `scale(${zoom})`,
              transformOrigin: "50% 78%",
            }}
          >
            <svg width="100%" height="100%" viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
              {/* v3.8 anti-slop: داخل الخلية أplat خفيف — لا تدرج */}
              <circle cx={cx} cy={cy} r={r} fill={alpha(COLORS.neutral.creme, 0.1)} />
              <circle
                cx={cx} cy={cy} r={r}
                fill="none"
                stroke={alpha(COLORS.neutral.creme, 0.5)}
                strokeWidth={3}
              />
              <circle cx={cx} cy={cy} r={r - 26} fill="none" stroke={alpha(COLORS.neutral.blanc, 0.1)} strokeWidth={1.4} />
              <circle cx={cx} cy={cy} r={r + 26} fill="none" stroke={alpha(COLORS.orange.o30, 0.22)} strokeWidth={1.4} />
              {markers.map(([ang, d, size], i) => {
                const mx = cx + r * Math.sin(ang);
                const my = cy - r * Math.cos(ang);
                const mt = expo(frame, d + 12, DUR.short);
                return (
                  <g key={i} transform={`translate(${mx}, ${my}) scale(${mt})`}>
                    <circle r={size / 2} fill={alpha(COLORS.neutral.creme, 0.14)} stroke={alpha(COLORS.neutral.creme, 0.4)} strokeWidth={1.6} />
                    <circle cx={-6} cy={-4} r={size / 5.5} fill={COLORS.brand.secondary} />
                    <circle cx={7} cy={5} r={size / 7} fill={COLORS.orange.o60} />
                    <circle cx={-2} cy={8} r={size / 9} fill={COLORS.brand.primary} />
                  </g>
                );
              })}
            </svg>
            <div style={{ position: "absolute", left: 0, top: 0, width: "100%", height: "100%" }}>
              <DiagramLabel x={30} y={62} text="الواسم" term="Marqueur du soi" domain="biology" delay={54} linkLength={90} />
              <DiagramLabel x={72} y={52} text="الغشاء الهيولي" term="Membrane plasmique" domain="biology" delay={66} side="left" linkLength={110} />
            </div>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S04 — هدف الدرس */
export const Objective: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneFade>
      <SceneShell domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l }}>
          <div style={{ position: "relative", width: 260, height: 260 }}>
            {[0, 12, 24].map((d, i) => {
              const t = expo(frame, d, DUR.long);
              return (
                <div
                  key={i}
                  style={{
                    position: "absolute",
                    inset: 0,
                    borderRadius: "50%",
                    border: `2px solid ${alpha(COLORS.brand.primary, 0.55 - i * 0.13)}`,
                    transform: `scale(${0.4 + 0.6 * t})`,
                    opacity: t,
                  }}
                />
              );
            })}
            <div
              style={{
                position: "absolute",
                inset: 0,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              <Icon name="target" size={120} color={COLORS.brand.primary} delay={4} />
            </div>
          </div>
          <AnimatedTitle
            title="كيف يميّز جهازُ المناعة الذاتَ من اللاذات؟"
            domain="biology"
            delay={16}
            size={TEXT_SIZES.title - 6}
          />
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.s,
              padding: `${SPACING.xs + 4}px ${SPACING.xl}px`,
              borderRadius: RADIUS.pill,
              background: COLORS.panel.fill,
              border: `1px solid ${COLORS.panel.border}`,
              opacity: expo(frame, 40, DUR.reveal),
              transform: `translateY(${(1 - expo(frame, 40, DUR.reveal)) * 18}px)`,
            }}
          >
            <Icon name="clock" size={34} color={COLORS.orange.o60} static />
            <span style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: TEXT_SIZES.chip + 4, color: COLORS.orange.o60 }}>
              دقيقتان فقط
            </span>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S05 — بطاقة الفصل 1 */
export const ChapterOne: React.FC = () => (
  <SceneShell domain="biology" showProgress={false}>
    <ChapterCard number="01" title="واسمات الذات" subtitle="الزمر الدموية والتوافق" icon="graduation-cap" domain="biology" />
    <ChapterSweep />
  </SceneShell>
);

/* ============================================================ S06 — تعريف الذات واللاذات (كاريوكي) */
export const Definition: React.FC = () => {
  const frame = useCurrentFrame();
  const words = VOICE_WORDS["S06"] ?? [];
  const soi = words.slice(0, 5);
  const nonSoi = words.slice(5);
  const rightIn = expo(frame, 6, DUR.reveal);
  const leftIn = expo(frame, 14, DUR.reveal);
  return (
    <SceneFade>
      <SceneShell chapter="واسمات الذات" domain="biology">
        <div style={{ display: "flex", alignItems: "stretch", gap: SPACING.xl, width: "86%", justifyContent: "center" }}>
          <div
            style={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.m,
              padding: `${SPACING.l}px ${SPACING.m}px`,
              borderRadius: RADIUS.l,
              background: alpha(COLORS.neutral.creme, 0.05),
              border: `1.5px solid ${alpha(COLORS.neutral.creme, 0.4)}`,
              opacity: rightIn,
              transform: `translateX(${(1 - rightIn) * 40}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
              <Icon name="layers" size={44} color={COLORS.neutral.creme} static />
              <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label, color: COLORS.neutral.blanc }}>
                الذات (Soi)
              </span>
            </div>
            <KineticText words={soi} size={TEXT_SIZES.caption} domain="biology" highlightStyle="underline" align="center" />
          </div>

          <DividerNode height={340} delay={10} />

          <div
            style={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              gap: SPACING.m,
              padding: `${SPACING.l}px ${SPACING.m}px`,
              borderRadius: RADIUS.l,
              background: alpha(COLORS.brand.primary, 0.06),
              border: `1.5px solid ${alpha(COLORS.brand.primary, 0.5)}`,
              opacity: leftIn,
              transform: `translateX(${(1 - leftIn) * -40}px)`,
            }}
          >
            <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
              <Icon name="virus" size={44} color={COLORS.brand.primary} static />
              <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label, color: COLORS.text.primary }}>
                اللاذات (Non-soi)
              </span>
            </div>
            <KineticText words={nonSoi} size={TEXT_SIZES.caption} domain="genetics" highlightStyle="underline" align="center" />
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S07 — مستضدات الزمر ABO */
export const AboGroups: React.FC = () => {
  const frame = useCurrentFrame();
  const groups = [
    { key: "A", cap: "مستضد A", ants: [{ label: "A", ax: 30, ay: 26 }, { label: "A", ax: 66, ay: 40 }, { label: "A", ax: 42, ay: 70 }] },
    { key: "B", cap: "مستضد B", ants: [{ label: "B", ax: 34, ay: 34 }, { label: "B", ax: 62, ay: 64 }, { label: "B", ax: 58, ay: 20 }] },
    { key: "AB", cap: "مستضدان معاً", ants: [{ label: "A", ax: 30, ay: 30 }, { label: "B", ax: 64, ay: 32 }, { label: "A", ax: 44, ay: 68 }, { label: "B", ax: 68, ay: 62 }] },
    { key: "O", cap: "بلا مستضدات", ants: [] },
  ];
  return (
    <SceneFade>
      <SceneShell chapter="واسمات الذات" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle
            title="مستضدات A وB على الكريات الحمراء"
            subtitle="وعلى هذا الأساس تُبنى الزمر"
            domain="biology"
            delay={4}
            size={TEXT_SIZES.subtitle + 6}
          />
          <div style={{ display: "flex", alignItems: "flex-end", gap: SPACING.xxl, direction: "rtl" }}>
            {groups.map((g, i) => (
              <div
                key={g.key}
                style={{
                  display: "flex",
                  flexDirection: "column",
                  alignItems: "center",
                  gap: SPACING.m,
                  opacity: expo(frame, 8 + i * 6, DUR.reveal),
                  transform: `translateY(${(1 - expo(frame, 8 + i * 6, DUR.reveal)) * 34}px)`,
                }}
              >
                <CellDisc size={210} delay={14 + i * 6} antigens={g.ants} />
                <div
                  style={{
                    fontFamily: FONTS.heading,
                    fontWeight: 800,
                    fontSize: TEXT_SIZES.subtitle,
                    color: i === 3 ? COLORS.orange.o60 : COLORS.text.primary,
                    opacity: 1,
                  }}
                >
                  {g.key}
                </div>
                <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip - 2, color: COLORS.text.muted }}>
                  {g.cap}
                </div>
              </div>
            ))}
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S08 — الراصّات والتراص */
export const Agglutination: React.FC = () => {
  const frame = useCurrentFrame();
  const close = expo(frame, 66, DUR.long);
  const gap = 300 - close * 190;
  return (
    <SceneFade>
      <SceneShell chapter="واسمات الذات" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l }}>
          <AnimatedTitle
            title="الراصّات: أجسام مضادة في المصل"
            domain="biology"
            delay={4}
            size={TEXT_SIZES.subtitle + 4}
          />
          <div style={{ position: "relative", width: 1100, height: 430, direction: "rtl" }}>
            <div
              style={{
                position: "absolute",
                right: 548 - gap,
                top: 110,
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: SPACING.s,
              }}
            >
              <CellDisc
                size={190}
                delay={12}
                antigens={[
                  { label: "A", ax: 34, ay: 30 },
                  { label: "A", ax: 62, ay: 44 },
                  { label: "A", ax: 40, ay: 66 },
                ]}
              />
            </div>
            <div
              style={{
                position: "absolute",
                left: 548 - gap,
                top: 110,
              }}
            >
              <CellDisc
                size={190}
                delay={20}
                antigens={[
                  { label: "B", ax: 40, ay: 32 },
                  { label: "B", ax: 64, ay: 58 },
                  { label: "B", ax: 32, ay: 62 },
                ]}
              />
            </div>
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: 60,
                transform: "translateX(-50%)",
                display: "flex",
                gap: 6,
              }}
            >
              <YAb delay={40} size={92} />
              <YAb delay={46} size={78} flip drift={10} />
              <YAb delay={52} size={88} drift={-8} />
            </div>
            <div
              style={{
                position: "absolute",
                left: "50%",
                top: 322,
                transform: `translateX(-50%) scale(${expo(frame, 84, DUR.reveal)})`,
              }}
            >
              <CalloutBadge text="تراص (Agglutination) — خطر النقل غير المتوافق" tone="danger" icon="alert-triangle" delay={84} />
            </div>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S09 — بطاقة توافق الزمر */
export const CompatTable: React.FC = () => {
  const frame = useCurrentFrame();
  const rows = [
    { g: "A", give: "A · AB", recv: "A · O" },
    { g: "B", give: "B · AB", recv: "B · O" },
    { g: "AB", give: "AB", recv: "الجميع", badge: "متلقية عامة" },
    { g: "O", give: "الجميع", recv: "O", badge: "معطية عامة" },
  ];
  const head = ["الزمرة", "تعطي لـ", "تتلقى من"];
  return (
    <SceneFade>
      <SceneShell chapter="واسمات الذات" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle title="بطاقة توافق الزمر" domain="biology" delay={4} size={TEXT_SIZES.subtitle + 4} />
          <div style={{ width: 980, display: "flex", flexDirection: "column", gap: SPACING.s }}>
            <div
              style={{
                display: "grid",
                gridTemplateColumns: "1fr 1.4fr 1.4fr",
                gap: 0,
                padding: `${SPACING.s}px ${SPACING.m}px`,
                borderRadius: RADIUS.m,
                background: alpha(COLORS.bg.raised, 0.65),
                border: `1px solid ${COLORS.panel.border}`,
              }}
            >
              {head.map((h) => (
                <div
                  key={h}
                  style={{
                    fontFamily: FONTS.body,
                    fontWeight: 600,
                    fontSize: TEXT_SIZES.chip + 2,
                    color: COLORS.orange.o60,
                    textAlign: "center",
                  }}
                >
                  {h}
                </div>
              ))}
            </div>
            {rows.map((r, i) => {
              const t = expo(frame, 14 + i * 6, DUR.reveal);
              const special = r.badge !== undefined;
              return (
                <div
                  key={r.g}
                  style={{
                    display: "grid",
                    gridTemplateColumns: "1fr 1.4fr 1.4fr",
                    alignItems: "center",
                    padding: `${SPACING.s + 4}px ${SPACING.m}px`,
                    borderRadius: RADIUS.m,
                    background: special ? alpha(COLORS.brand.primary, 0.08) : COLORS.panel.fill,
                    border: special
                      ? `1.5px solid ${alpha(COLORS.brand.primary, 0.55)}`
                      : `1px solid ${COLORS.panel.border}`,
                    opacity: t,
                    transform: `translateX(${(1 - t) * 60}px)`,
                  }}
                >
                  <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 4, color: COLORS.text.primary, textAlign: "center" }}>
                    {r.g}
                  </div>
                  <div style={{ display: "flex", justifyContent: "center", gap: SPACING.s }}>
                    <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip, color: COLORS.text.secondary }}>
                      {r.give}
                    </span>
                  </div>
                  <div style={{ display: "flex", justifyContent: "center", gap: SPACING.s, alignItems: "center" }}>
                    <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip, color: COLORS.text.secondary }}>
                      {r.recv}
                    </span>
                    {special ? (
                      <div
                        style={{
                          padding: "4px 18px",
                          borderRadius: RADIUS.pill,
                          background: COLORS.brand.primary,
                          color: COLORS.text.onBrand,
                          fontFamily: FONTS.body,
                          fontWeight: 800,
                          fontSize: TEXT_SIZES.chip - 4,
                          transform: `scale(${expo(frame, 60 + i * 8, DUR.reveal)})`,
                        }}
                      >
                        {r.badge}
                      </div>
                    ) : null}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S10 — بطاقة الفصل 2 */
export const ChapterTwo: React.FC = () => (
  <SceneShell domain="genetics" showProgress={false}>
    <ChapterCard number="02" title="معقّد التوافق النسيجي" subtitle="CMH — بطاقة الهوية الوراثية" icon="chromosome" domain="genetics" />
    <ChapterSweep />
  </SceneShell>
);

/* ============================================================ S11 — جينات الزوج الصبغي 6 */
export const Chromosome6: React.FC = () => {
  const frame = useCurrentFrame();
  const appear = expo(frame, 8, DUR.reveal);
  const bandIn = expo(frame, 36, DUR.long);
  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="genetics" quiet>
        <div style={{ display: "flex", alignItems: "center", gap: SPACING.xxl }}>
          <div style={{ position: "relative", transform: `scale(${appear})` }}>
            <svg width={400} height={620} viewBox="0 0 400 620">
              {[-72, 72].map((dx) => (
                <g key={dx} transform={`translate(${dx}, 0)`}>
                  <path
                    d="M -46 40 Q -52 150 -38 255 L -38 365 Q -52 470 -46 580 Q 0 604 46 580 Q 52 470 38 365 L 38 255 Q 52 150 46 40 Q 0 16 -46 40 Z"
                    fill={alpha(COLORS.bg.raised, 0.95)}
                    stroke={alpha(COLORS.neutral.creme, 0.45)}
                    strokeWidth={2}
                  />
                  {[90, 130, 168, 208, 300, 340, 380, 420, 500, 540].map((y) => (
                    <line key={y} x1={-30} y1={y} x2={30} y2={y} stroke={alpha(COLORS.neutral.blanc, 0.09)} strokeWidth={7} strokeLinecap="round" />
                  ))}
                </g>
              ))}
              <circle cx={0} cy={310} r={30} fill={alpha(COLORS.neutral.creme, 0.2)} stroke={alpha(COLORS.neutral.creme, 0.6)} strokeWidth={2.4} />
              {[-72, 72].map((dx) => (
                <g key={`b${dx}`}>
                  <rect
                    x={dx - 30}
                    y={196}
                    width={60}
                    height={26}
                    rx={13}
                    fill={alpha(COLORS.brand.primary, 0.85)}
                  />
                </g>
              ))}
            </svg>
          </div>

          <div style={{ display: "flex", flexDirection: "column", gap: SPACING.m, maxWidth: 760 }}>
            <AnimatedTitle
              title="جينات على الزوج الصبغي 6"
              subtitle="ترمّز غليكوبروتينات غشائية تُعرّف صاحبها"
              domain="genetics"
              delay={14}
              align="right"
              size={TEXT_SIZES.subtitle}
            />
            <div style={{ display: "flex", alignItems: "center", gap: SPACING.m, opacity: bandIn }}>
              <SmartArrow direction="left" length={90} color={COLORS.brand.primary} delay={40} />
              <div
                style={{
                  padding: `${SPACING.xs + 4}px ${SPACING.l}px`,
                  borderRadius: RADIUS.pill,
                  background: alpha(COLORS.brand.primary, 0.1),
                  border: `1.5px solid ${alpha(COLORS.brand.primary, 0.55)}`,
                  fontFamily: FONTS.body,
                  fontWeight: 700,
                  fontSize: TEXT_SIZES.chip + 4,
                  color: COLORS.orange.o60,
                }}
              >
                جينات CMH — بطاقة هوية وراثية
              </div>
            </div>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};
