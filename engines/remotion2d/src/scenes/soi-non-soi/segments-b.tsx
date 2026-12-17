/**
 * مشاهد درس «الذات واللاذات» — الجزء الثاني: S12 مقارنة CMH حتى S22 شاشة النهاية.
 * مشهد S13 هو واجهة «الحرفية»: خلية بمظهر رندرات المجهر داخل لوحة العلامة حصراً.
 */
import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { AnimatedTitle } from "../../components/AnimatedTitle";
import { CalloutBadge } from "../../components/CalloutBadge";
import { DiagramLabel } from "../../components/DiagramLabel";
import { EndCard } from "../../components/EndCard";
import { Icon } from "../../components/Icon";
import { SceneShell } from "../../components/SceneShell";
import { SmartArrow } from "../../components/SmartArrow";
import {COLORS, DUR, FONTS, RADIUS, SPACING, TEXT_SIZES, alpha, clampZoom} from "../../theme";
import { CellDisc, DividerNode, FactBadge, GlassCard, NodeDot, SceneFade, expo, rand } from "./kit";

/* ============================================================ S12 — CMH-I مقابل CMH-II */
export const CmhCompare: React.FC = () => {
  const frame = useCurrentFrame();
  const rightIn = expo(frame, 6, DUR.reveal);
  const leftIn = expo(frame, 16, DUR.reveal);
  // عقد CMH-I: موزعة بانتظام على محيط خلية جسمية
  const cmh1 = Array.from({ length: 7 }, (_, i) => {
    const a = (i / 7) * Math.PI * 2 - Math.PI / 2;
    return { ax: 50 + 46 * Math.cos(a), ay: 50 + 46 * Math.sin(a), i };
  });
  // عقد CMH-II: كثيفة على خلية عارضة تحمل ببتيداً غريباً
  const cmh2 = Array.from({ length: 9 }, (_, i) => {
    const a = (i / 9) * Math.PI * 2 - Math.PI / 2 + 0.3;
    return { ax: 50 + 47 * Math.cos(a), ay: 50 + 47 * Math.sin(a), i };
  });
  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="genetics" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle
            title="وجهان لهوية واحدة"
            domain="genetics"
            delay={4}
            size={TEXT_SIZES.subtitle + 4}
          />
          <div style={{ display: "flex", alignItems: "center", gap: SPACING.xxl }}>
            {/* يمين (RTL أولاً): خلية جسمية بـ CMH-I */}
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: SPACING.m,
                opacity: rightIn,
                transform: `translateX(${(1 - rightIn) * 46}px)`,
              }}
            >
              <div style={{ position: "relative", width: 250, height: 250 }}>
                <CellDisc size={250} delay={8} />
                {cmh1.map((p) => {
                  const t = expo(frame, 22 + p.i * 2, DUR.short);
                  return (
                    <div key={p.i} style={{ position: "absolute", left: `${p.ax}%`, top: `${p.ay}%`, transform: `translate(-50%, -50%) scale(${t})` }}>
                      <NodeDot size={13} />
                    </div>
                  );
                })}
              </div>
              <div style={{ textAlign: "center" }}>
                <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 6, color: COLORS.text.primary }}>
                  CMH-I
                </div>
                <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip - 2, color: COLORS.text.muted }}>
                  على كل الخلايا
                </div>
              </div>
            </div>

            <DividerNode height={300} delay={12} />

            {/* يسار: خلية عارضة بـ CMH-II وببتيد غريب */}
            <div
              style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                gap: SPACING.m,
                opacity: leftIn,
                transform: `translateX(${(1 - leftIn) * -46}px)`,
              }}
            >
              <div style={{ position: "relative", width: 250, height: 250 }}>
                <CellDisc size={250} delay={16} />
                {cmh2.map((p) => {
                  const t = expo(frame, 34 + p.i * 2, DUR.short);
                  return (
                    <div key={p.i} style={{ position: "absolute", left: `${p.ax}%`, top: `${p.ay}%`, transform: `translate(-50%, -50%) scale(${t})` }}>
                      <NodeDot size={15} color={COLORS.orange.o60} />
                    </div>
                  );
                })}
                {/* ببتيد غريب معروض على السطح */}
                <div
                  style={{
                    position: "absolute",
                    left: "50%",
                    top: "50%",
                    transform: `translate(-50%, -50%) scale(${expo(frame, 52, DUR.reveal)})`,
                    width: 58,
                    height: 58,
                    borderRadius: 14,
                    background: alpha(COLORS.brand.primary, 0.22),
                    border: `2px solid ${alpha(COLORS.brand.primary, 0.8)}`,
                    display: "flex",
                    alignItems: "center",
                    justifyContent: "center",
                  }}
                >
                  <Icon name="virus" size={34} color={COLORS.brand.primary} static />
                </div>
              </div>
              <div style={{ textAlign: "center" }}>
                <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 6, color: COLORS.text.primary }}>
                  CMH-II
                </div>
                <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip - 2, color: COLORS.text.muted }}>
                  على الخلايا العارضة فقط
                </div>
              </div>
            </div>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S13 — خلية بمظهر مجهري راقٍ (بديل Blender) */
export const CellShowcase: React.FC = () => {
  const frame = useCurrentFrame();
  const zoom = clampZoom(1 + 0.08 * expo(frame, 0, 165));
  const seed = rand(20261209);
  // v3.8 anti-slop: جسيمات الغبار الضوئي العائمة حُذفت — لا بوكيه ولا هالات
  const chromatin = Array.from({ length: 16 }, () => ({
    x: 250 + seed() * 500,
    y: 190 + seed() * 420,
    r: 3 + seed() * 5,
  }));

  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="biology" quiet showProgress={false}>
        <div
          style={{
            position: "relative",
            width: 1000,
            height: 700,
            transform: `scale(${zoom})`,
          }}
        >
          {/* الغشاء الهيولي — أplat شفاف خفيف بحد واضح (v3.8: لا تدرج ولا هالة) */}
          <div
            style={{
              position: "absolute",
              left: "50%",
              top: "50%",
              width: 580,
              height: 580,
              transform: "translate(-50%, -50%)",
              borderRadius: "50%",
              background: alpha(COLORS.neutral.creme, 0.06),
              border: `2px solid ${alpha(COLORS.neutral.creme, 0.4)}`,
            }}
          />

          {/* كثافة كروماتينية حول النواة — نقاط حادة */}
          {chromatin.map((c, i) => (
            <div
              key={`c${i}`}
              style={{
                position: "absolute",
                left: c.x,
                top: c.y,
                width: c.r,
                height: c.r,
                borderRadius: "50%",
                background: alpha(COLORS.neutral.creme, 0.3),
              }}
            />
          ))}

          {/* الشبكية الهيولية — منحنيات دافئة حول النواة */}
          <svg width={1000} height={700} style={{ position: "absolute", inset: 0 }}>
            <path
              d="M 560 300 C 640 260, 700 320, 688 400 C 678 470, 600 500, 545 470"
              fill="none"
              stroke={alpha(COLORS.orange.o30, 0.55)}
              strokeWidth={9}
              strokeLinecap="round"
            />
            <path
              d="M 552 268 C 620 220, 705 250, 720 330"
              fill="none"
              stroke={alpha(COLORS.orange.o30, 0.3)}
              strokeWidth={6}
              strokeLinecap="round"
            />
          </svg>

          {/* متقدرات مصقولة — كبسولات بأعراف داخلية */}
          {[
            { x: 640, y: 470, rot: -28, s: 1 },
            { x: 300, y: 250, rot: 24, s: 0.82 },
            { x: 360, y: 520, rot: 8, s: 0.9 },
          ].map((m, i) => (
            <div
              key={`m${i}`}
              style={{
                position: "absolute",
                left: m.x,
                top: m.y,
                transform: `rotate(${m.rot}deg) scale(${expo(frame, 26 + i * 8, DUR.reveal) * m.s})`,
              }}
            >
              <div
                style={{
                  width: 128,
                  height: 50,
                  borderRadius: 25,
                  background: alpha(COLORS.orange.o30, 0.85),
                  border: `1.5px solid ${alpha(COLORS.orange.o60, 0.7)}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  gap: 7,
                  padding: "0 16px",
                }}
              >
                {[0, 1, 2, 3].map((k) => (
                  <div
                    key={k}
                    style={{
                      width: 3.4,
                      height: 26,
                      borderRadius: 2,
                      background: alpha(COLORS.bg.deep, 0.4),
                      transform: `rotate(${k % 2 === 0 ? 14 : -14}deg)`,
                    }}
                  />
                ))}
              </div>
            </div>
          ))}

          {/* النواة البرتقالية — القلب (v3.8: قرص أplat لا يتنفس ولا يتوهج) */}
          <div
            style={{
              position: "absolute",
              left: 430,
              top: 280,
              width: 240,
              height: 240,
              transform: `scale(${expo(frame, 10, DUR.reveal)})`,
            }}
          >
            <div
              style={{
                position: "absolute",
                inset: 0,
                borderRadius: "50%",
                background: COLORS.brand.primary,
                border: `2px solid ${alpha(COLORS.neutral.creme, 0.28)}`,
              }}
            />
            {/* نوية */}
            <div
              style={{
                position: "absolute",
                left: 150,
                top: 150,
                width: 46,
                height: 46,
                borderRadius: "50%",
                background: COLORS.orange.o30,
              }}
            />
          </div>

          {/* تسميات علمية دقيقة */}
          <DiagramLabel x={16} y={22} text="الغشاء الهيولي" term="Membrane — شفافية بلورية" domain="biology" delay={54} linkLength={80} />
          <DiagramLabel x={88} y={52} text="النواة" term="Noyau — الواسم في القلب" domain="genetics" delay={66} side="left" linkLength={95} />
          <DiagramLabel x={12} y={84} text="متقدرة" term="Mitochondrie" domain="biology" delay={78} linkLength={70} />
        </div>

        <div style={{ position: "absolute", bottom: 64, right: 0, left: 0, display: "flex", justifyContent: "center" }}>
          <CalloutBadge text="خلية من جسمك — تحمل واسماتها" tone="info" icon="cell" delay={30} />
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S14 — آلية رفض الطعم */
export const RejectionFlow: React.FC = () => {
  const frame = useCurrentFrame();
  const steps = [
    { icon: "syringe", cap: "طعمة زرع", d: 8 },
    { icon: "virus", cap: "لاذات", d: 26 },
    { icon: "zap", cap: "استجابة مناعية", d: 44 },
    { icon: "alert-triangle", cap: "رفض الطعم", d: 62 },
  ];
  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xxl }}>
          <AnimatedTitle
            title="لماذا يُرفض الطعم؟"
            subtitle="واسمٌ غريب يكفي لإطلاق الاستجابة"
            domain="biology"
            delay={4}
            size={TEXT_SIZES.subtitle + 4}
          />
          <div style={{ display: "flex", alignItems: "center", gap: SPACING.m, direction: "rtl" }}>
            {steps.map((s, i) => {
              const t = expo(frame, s.d, DUR.reveal);
              const last = i === steps.length - 1;
              return (
                <React.Fragment key={s.icon}>
                  <div
                    style={{
                      display: "flex",
                      flexDirection: "column",
                      alignItems: "center",
                      gap: SPACING.s,
                      opacity: t,
                      transform: `translateY(${(1 - t) * 30}px) scale(${0.9 + 0.1 * t})`,
                    }}
                  >
                    <div
                      style={{
                        width: 168,
                        height: 168,
                        borderRadius: RADIUS.l,
                        background: last ? alpha(COLORS.brand.primary, 0.12) : COLORS.panel.fill,
                        border: last
                          ? `2px solid ${alpha(COLORS.brand.primary, 0.75)}`
                          : `1px solid ${COLORS.panel.border}`,
                        display: "flex",
                        alignItems: "center",
                        justifyContent: "center",
                      }}
                    >
                      <Icon name={s.icon} size={78} color={last ? COLORS.brand.primary : COLORS.neutral.creme} delay={s.d + 4} />
                    </div>
                    <span
                      style={{
                        fontFamily: FONTS.body,
                        fontWeight: 600,
                        fontSize: TEXT_SIZES.chip,
                        color: last ? COLORS.orange.o60 : COLORS.text.secondary,
                      }}
                    >
                      {s.cap}
                    </span>
                  </div>
                  {i < steps.length - 1 ? (
                    <SmartArrow direction="left" length={92} color={COLORS.brand.primary} delay={s.d + 14} thickness={3} />
                  ) : null}
                </React.Fragment>
              );
            })}
          </div>
          <div style={{ opacity: expo(frame, 84, DUR.reveal) }}>
            <CalloutBadge text="تشابه الواسمات يخفف الرفض" tone="warning" icon="heart-pulse" delay={84} />
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S15 — بطاقة المتبرع والمتلقّي */
export const DonorRecipient: React.FC = () => {
  const frame = useCurrentFrame();
  const rightIn = expo(frame, 6, DUR.reveal);
  const leftIn = expo(frame, 16, DUR.reveal);
  const checkT = expo(frame, 52, DUR.reveal);
  const PersonCard: React.FC<{ title: string; term: string; icon: string; delay: number; t: number; dx: number }> = ({
    title, term, icon, delay, t, dx,
  }) => (
    <div
      style={{
        width: 400,
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: SPACING.m,
        padding: `${SPACING.l}px ${SPACING.m}px`,
        borderRadius: RADIUS.l,
        background: COLORS.panel.fill,
        border: `1.5px solid ${COLORS.panel.border}`,
        opacity: t,
        transform: `translateX(${(1 - t) * dx}px)`,
      }}
    >
      <div
        style={{
          width: 110,
          height: 110,
          borderRadius: "50%",
          background: COLORS.bg.raised,
          border: `2px solid ${alpha(COLORS.neutral.creme, 0.45)}`,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <Icon name={icon} size={54} color={COLORS.neutral.creme} delay={delay + 6} />
      </div>
      <div style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 8, color: COLORS.text.primary }}>
        {title}
      </div>
      <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip - 4, color: COLORS.text.muted }}>
        {term}
      </div>
      <div style={{ display: "flex", gap: 8 }}>
        {[0, 1, 2].map((k) => (
          <NodeDot key={k} size={11} delay={delay + 14 + k * 3} />
        ))}
      </div>
    </div>
  );
  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle title="قبل كل عملية زرع" domain="biology" delay={4} size={TEXT_SIZES.subtitle + 4} />
          <div style={{ display: "flex", alignItems: "center", gap: SPACING.l }}>
            <PersonCard title="المتبرع" term="Donneur — واسماته تُفحص" icon="heart-pulse" delay={6} t={rightIn} dx={46} />
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.s }}>
              <div
                style={{
                  width: 118,
                  height: 118,
                  borderRadius: "50%",
                  border: `3px solid ${alpha(COLORS.brand.primary, 0.85)}`,
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  transform: `scale(${checkT})`,
                  background: alpha(COLORS.brand.primary, 0.08),
                }}
              >
                <Icon name="check-circle" size={62} color={COLORS.brand.primary} static />
              </div>
              <span style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.chip, color: COLORS.orange.o60, opacity: checkT }}>
                توافق
              </span>
            </div>
            <PersonCard title="المتلقّي" term="Receveur — بطاقته تُقرأ" icon="stethoscope" delay={16} t={leftIn} dx={-46} />
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S16 — الفحص ليس روتيناً */
export const Stakes: React.FC = () => {
  const frame = useCurrentFrame();
  const Tube: React.FC<{ ok: boolean; delay: number }> = ({ ok, delay }) => {
    const t = expo(frame, delay, DUR.reveal);
    const fill = expo(frame, delay + 10, DUR.long);
    const seal = expo(frame, delay + 34, DUR.reveal);
    const edge = ok ? COLORS.neutral.creme : COLORS.brand.primary;
    return (
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.m, opacity: t }}>
        <div
          style={{
            width: 108,
            height: 280,
            borderRadius: "54px 54px 60px 60px",
            border: `3px solid ${alpha(edge, 0.75)}`,
            background: alpha(COLORS.neutral.blanc, 0.04),
            position: "relative",
            overflow: "hidden",
            display: "flex",
            flexDirection: "column",
            justifyContent: "flex-end",
          }}
        >
          <div
            style={{
              height: `${62 * fill}%`,
              margin: 6,
              borderRadius: "48px 48px 54px 54px",
              background: ok ? alpha(COLORS.neutral.creme, 0.88) : alpha(COLORS.brand.primary, 0.92),
            }}
          />
        </div>
        <div
          style={{
            transform: `scale(${0.5 + 0.5 * seal})`,
            opacity: seal,
            display: "flex",
            alignItems: "center",
            gap: SPACING.xs,
          }}
        >
          <Icon name={ok ? "check-circle" : "alert-triangle"} size={40} color={ok ? COLORS.neutral.creme : COLORS.brand.primary} static />
          <span
            style={{
              fontFamily: FONTS.body,
              fontWeight: 700,
              fontSize: TEXT_SIZES.chip,
              color: ok ? COLORS.neutral.creme : COLORS.orange.o60,
            }}
          >
            {ok ? "توافق" : "خطر"}
          </span>
        </div>
      </div>
    );
  };
  return (
    <SceneFade>
      <SceneShell chapter="معقّد التوافق النسيجي" domain="biology" quiet>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle
            title="فحصُ الزمرة ليس روتيناً"
            subtitle="إنه الفارق بين نجاةٍ وخطر"
            domain="biology"
            delay={4}
            size={TEXT_SIZES.subtitle + 4}
          />
          <div style={{ display: "flex", alignItems: "center", gap: SPACING.xxl }}>
            <Tube ok delay={12} />
            <div style={{ width: 2, height: 240, background: alpha(COLORS.neutral.blanc, 0.1) }} />
            <Tube ok={false} delay={26} />
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S17 — عنوان التركيب */
export const SummaryTitle: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneFade>
      <SceneShell domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <Icon name="graduation-cap" size={110} color={COLORS.brand.primary} delay={4} />
          <AnimatedTitle
            title="ما يجب أن تتذكره"
            subtitle="ثلاث حقائق تختصر الدرس كله"
            domain="biology"
            delay={10}
            size={TEXT_SIZES.title - 4}
          />
          <div style={{ display: "flex", gap: SPACING.m }}>
            {[0, 1, 2].map((i) => {
              const t = expo(frame, 30 + i * 6, DUR.reveal);
              return (
                <div
                  key={i}
                  style={{
                    width: 300,
                    height: 118,
                    borderRadius: RADIUS.l,
                    border: `1.5px dashed ${alpha(COLORS.neutral.creme, 0.3)}`,
                    background: alpha(COLORS.neutral.blanc, 0.03),
                    opacity: t,
                    transform: `translateY(${(1 - t) * 22}px)`,
                  }}
                />
              );
            })}
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S18 + S19 — بطاقات الحقائق الثلاث */
const FACTS = [
  { n: "١", title: "الزمرة", body: "مستضدات A وB على الكريات الحمراء", icon: "droplets" },
  { n: "٢", title: "CMH", body: "بطاقة هوية وراثية على كل خلية", icon: "chromosome" },
  { n: "٣", title: "القاعدة", body: "كل واسم غريب يعامل معاملة اللاذات", icon: "virus" },
];

export const FactsOneTwo: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneFade>
      <SceneShell domain="biology" quiet>
        <div style={{ display: "flex", gap: SPACING.l }}>
          {FACTS.slice(0, 2).map((f, i) => (
            <GlassCard key={f.n} delay={8 + i * 8} style={{ width: 560, padding: SPACING.l, display: "flex", alignItems: "center", gap: SPACING.l }}>
              <FactBadge n={f.n} delay={14 + i * 8} />
              <div style={{ display: "flex", flexDirection: "column", gap: SPACING.xs }}>
                <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
                  <Icon name={f.icon} size={34} color={COLORS.orange.o60} static />
                  <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 10, color: COLORS.text.primary }}>
                    {f.title}
                  </span>
                </div>
                <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip + 2, color: COLORS.text.secondary, lineHeight: 1.5 }}>
                  {f.body}
                </span>
              </div>
            </GlassCard>
          ))}
          {/* البطاقة الثالثة ظل انتظار */}
          <div
            style={{
              width: 560,
              padding: SPACING.l,
              borderRadius: RADIUS.l,
              border: `1.5px dashed ${alpha(COLORS.neutral.creme, 0.3)}`,
              opacity: 0.6,
            }}
          />
        </div>
      </SceneShell>
    </SceneFade>
  );
};

export const FactThree: React.FC = () => {
  const frame = useCurrentFrame();
  const third = expo(frame, 8, DUR.reveal);
  return (
    <SceneFade>
      <SceneShell domain="biology" quiet>
        <div style={{ display: "flex", gap: SPACING.l }}>
          {FACTS.map((f, i) => {
            const isThird = i === 2;
            if (!isThird) {
              return (
                <GlassCard key={f.n} delay={0} style={{ width: 560, padding: SPACING.l, display: "flex", alignItems: "center", gap: SPACING.l }}>
                  <FactBadge n={f.n} delay={2} />
                  <div style={{ display: "flex", flexDirection: "column", gap: SPACING.xs }}>
                    <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
                      <Icon name={f.icon} size={34} color={COLORS.orange.o60} static />
                      <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 10, color: COLORS.text.primary }}>
                        {f.title}
                      </span>
                    </div>
                    <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip + 2, color: COLORS.text.secondary, lineHeight: 1.5 }}>
                      {f.body}
                    </span>
                  </div>
                </GlassCard>
              );
            }
            return (
              <div
                key={f.n}
                style={{
                  width: 560,
                  padding: SPACING.l,
                  borderRadius: RADIUS.l,
                  background: COLORS.panel.fill,
                  border: `2px solid ${alpha(COLORS.brand.primary, 0.65)}`,
                  display: "flex",
                  alignItems: "center",
                  gap: SPACING.l,
                  opacity: third,
                  transform: `scale(${0.92 + 0.08 * third})`,
                }}
              >
                <FactBadge n={f.n} delay={10} />
                <div style={{ display: "flex", flexDirection: "column", gap: SPACING.xs }}>
                  <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
                    <Icon name={f.icon} size={34} color={COLORS.orange.o60} static />
                    <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 10, color: COLORS.text.primary }}>
                      {f.title}
                    </span>
                  </div>
                  <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip + 2, color: COLORS.text.secondary, lineHeight: 1.5 }}>
                    {f.body}
                  </span>
                </div>
              </div>
            );
          })}
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S20 — بطاقة هوية الجسم */
export const BodyIdCard: React.FC = () => {
  const frame = useCurrentFrame();
  const cardT = expo(frame, 4, DUR.reveal);
  const stampT = expo(frame, 40, DUR.reveal);
  const rows = [
    { k: "الزمرة (ABO)", v: "مستضدات على الكريات الحمراء", icon: "droplets" },
    { k: "الواسمات (CMH)", v: "على كل خلية — بطاقة وراثية", icon: "chromosome" },
  ];
  return (
    <SceneFade>
      <SceneShell domain="biology" quiet>
        <div
          style={{
            width: 900,
            borderRadius: RADIUS.l,
            background: COLORS.bg.raised,
            border: `1.5px solid ${alpha(COLORS.neutral.creme, 0.35)}`,
            transform: `translateY(${(1 - cardT) * 40}px) rotate(-1deg)`,
            opacity: cardT,
            overflow: "hidden",
            position: "relative",
          }}
        >
          <div
            style={{
              display: "flex",
              alignItems: "center",
              justifyContent: "space-between",
              padding: `${SPACING.m}px ${SPACING.l}px`,
              background: alpha(COLORS.bg.deep, 0.5),
              borderBottom: `2px solid ${alpha(COLORS.brand.primary, 0.5)}`,
            }}
          >
            <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label - 8, color: COLORS.text.primary }}>
              بطاقة هوية الجسم
            </span>
            <div style={{ display: "flex", alignItems: "center", gap: SPACING.s }}>
              <NodeDot size={10} delay={16} />
              <span style={{ fontFamily: FONTS.body, fontWeight: 600, fontSize: TEXT_SIZES.chip - 4, color: COLORS.orange.o60 }}>
                EDUAI Learning
              </span>
            </div>
          </div>

          <div style={{ display: "flex", gap: SPACING.l, padding: SPACING.l }}>
            <div
              style={{
                width: 190,
                height: 190,
                borderRadius: RADIUS.m,
                background: alpha(COLORS.neutral.blanc, 0.05),
                border: `1px solid ${COLORS.panel.border}`,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
                flexShrink: 0,
              }}
            >
              <Icon name="cell" size={100} color={COLORS.neutral.creme} delay={14} />
            </div>
            <div style={{ display: "flex", flexDirection: "column", gap: SPACING.m, flex: 1, justifyContent: "center" }}>
              {rows.map((r, i) => (
                <div
                  key={r.k}
                  style={{
                    display: "flex",
                    alignItems: "center",
                    gap: SPACING.m,
                    padding: `${SPACING.s}px ${SPACING.m}px`,
                    borderRadius: RADIUS.m,
                    background: alpha(COLORS.neutral.blanc, 0.04),
                    opacity: expo(frame, 18 + i * 8, DUR.reveal),
                  }}
                >
                  <Icon name={r.icon} size={36} color={COLORS.brand.primary} static />
                  <div>
                    <div style={{ fontFamily: FONTS.body, fontWeight: 700, fontSize: TEXT_SIZES.chip, color: COLORS.orange.o60 }}>
                      {r.k}
                    </div>
                    <div style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip - 4, color: COLORS.text.secondary }}>
                      {r.v}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* ختم الدرس */}
          <div
            style={{
              position: "absolute",
              left: 64,
              bottom: 44,
              padding: `${SPACING.xs + 2}px ${SPACING.l}px`,
              border: `3px solid ${alpha(COLORS.brand.primary, 0.85)}`,
              borderRadius: RADIUS.m,
              transform: `rotate(-11deg) scale(${1.7 - 0.7 * stampT})`,
              opacity: stampT * 0.95,
            }}
          >
            <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.chip + 4, color: COLORS.orange.o60 }}>
              الذات واللاذات
            </span>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S21 — دعوة للعمل (CTA) */
export const CtaCard: React.FC = () => {
  const frame = useCurrentFrame();
  const pillT = expo(frame, 18, DUR.reveal);
  return (
    <SceneFade>
      <SceneShell domain="biology">
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.xl }}>
          <AnimatedTitle title="شكراً لمتابعتكم" domain="biology" delay={4} size={TEXT_SIZES.subtitle + 10} />
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.m,
              padding: `${SPACING.m}px ${SPACING.xl}px`,
              borderRadius: RADIUS.pill,
              background: COLORS.brand.primary,
              transform: `scale(${0.9 + 0.1 * pillT})`,
              opacity: pillT,
            }}
          >
            <Icon name="play" size={46} color={COLORS.text.onBrand} static />
            <span style={{ fontFamily: FONTS.heading, fontWeight: 800, fontSize: TEXT_SIZES.label, color: COLORS.text.onBrand }}>
              التمرين المرافق
            </span>
          </div>
          <div
            style={{
              display: "flex",
              alignItems: "center",
              gap: SPACING.s,
              padding: `${SPACING.xs + 4}px ${SPACING.xl}px`,
              borderRadius: RADIUS.pill,
              background: COLORS.panel.fill,
              border: `1.5px solid ${COLORS.panel.border}`,
              opacity: expo(frame, 44, DUR.reveal),
            }}
          >
            <Icon name="lightbulb" size={32} color={COLORS.orange.o60} static />
            <span style={{ fontFamily: FONTS.body, fontWeight: 500, fontSize: TEXT_SIZES.chip, color: COLORS.text.secondary }}>
              شاركونا أسئلتكم في التعليقات
            </span>
          </div>
        </div>
      </SceneShell>
    </SceneFade>
  );
};

/* ============================================================ S22 — شاشة النهاية (تلاشٍ نظيف) */
export const EndScene: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const fadeOut = interpolate(
    frame,
    [durationInFrames - DUR.long, durationInFrames],
    [0, 1],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );
  return (
    <SceneShell showLogo={false} showProgress={false}>
      <EndCard
        lessonTitle="الذات واللاذات — بطاقة هوية الجسم"
        cta="اشترك في EDUAI Learning"
        nextLesson="الفاعلون في المناعة النوعية"
      />
      <AbsoluteFill
        style={{
          backgroundColor: COLORS.bg.deep,
          opacity: fadeOut,
          pointerEvents: "none",
          zIndex: 80,
        }}
      />
    </SceneShell>
  );
};
