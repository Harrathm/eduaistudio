import React from "react";
import { AbsoluteFill, Img, Series, staticFile } from "remotion";
import { AnimatedTitle } from "../components/AnimatedTitle";
import { BarChart } from "../components/BarChart";
import { CalloutBadge } from "../components/CalloutBadge";
import { ChapterCard } from "../components/ChapterCard";
import { ComparisonSplit } from "../components/ComparisonSplit";
import { CounterStat } from "../components/CounterStat";
import { DiagramLabel } from "../components/DiagramLabel";
import { DrawHighlight } from "../components/DrawHighlight";
import { EndCard } from "../components/EndCard";
import { FadeSlide } from "../components/FadeSlide";
import { FormulaCard } from "../components/FormulaCard";
import { Icon } from "../components/Icon";
import { KineticText } from "../components/KineticText";
import { LineChart } from "../components/LineChart";
import { LowerThird } from "../components/LowerThird";
import { QuizCard } from "../components/QuizCard";
import { SceneShell } from "../components/SceneShell";
import { SmartArrow } from "../components/SmartArrow";
import { StaggerReveal } from "../components/StaggerReveal";
import { SummaryMap } from "../components/SummaryMap";
import { Timeline } from "../components/Timeline";
import { TransitionStack } from "../components/TransitionStack";
import { TypewriterText } from "../components/TypewriterText";
import {COLORS, FONTS, RADIUS, TEXT_SIZES} from "../theme";

export const EDUAI_STORIES_ID = "EduaiStories";

/**
 * EduaiStories — معرض المكوّنات: كل مكوّن في قطاع مستقل مع بطاقة تعريف
 * (المعرّف + الفئة) — بديل Storybook خفيف يعمل داخل بيئة Remotion نفسها،
 * فيُختبر كل مكوّن بمعزل وبالخطوط والألوان الحقيقية.
 *
 * شغّله:        npm run dev ثم اختر EduaiStories
 * صدّره:        npm run render:stories
 * تحقّق آلياً:   npm run verify
 */

/* ---------- بطاقة تعريف المكوّن (شارة أعلى اليسار) ---------- */
const Tag: React.FC<{ id: string; category: string }> = ({ id, category }) => (
  <div
    style={{
      position: "absolute",
      top: 28,
      left: 40,
      display: "flex",
      alignItems: "center",
      gap: 12,
      direction: "rtl",
      fontFamily: FONTS.body,
      zIndex: 40,
    }}
  >
    <span
      style={{
        padding: "6px 18px",
        borderRadius: RADIUS.pill,
        background: COLORS.panel.fill,
        border: `1px solid ${COLORS.panel.border}`,
        fontSize: 24,
        color: COLORS.text.muted,
      }}
    >
      {category}
    </span>
    <span
      style={{
        padding: "6px 18px",
        borderRadius: RADIUS.pill,
        background: COLORS.brand.primary,
        fontSize: 24,
        fontWeight: 700,
        fontFamily: FONTS.heading,
        color: COLORS.text.onBrand,
        direction: "ltr",
      }}
    >
      {id}
    </span>
  </div>
);

/* ---------- غلاف قطاع موحد: هيكل + بطاقة تعريف + محتوى ---------- */
const Segment: React.FC<{
  id: string;
  category: string;
  children: React.ReactNode;
  chapter?: string | null;
  domain?: string;
  quiet?: boolean;
  showProgress?: boolean;
  showLogo?: boolean;
}> = ({ id, category, children, chapter = null, domain, quiet = false, showProgress = true, showLogo = true }) => (
  <SceneShell chapter={chapter} domain={domain} quiet={quiet} showProgress={showProgress} showLogo={showLogo}>
    <Tag id={id} category={category} />
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {children}
    </AbsoluteFill>
  </SceneShell>
);

/* ============ الفئة: titles ============ */

const SegAnimatedTitle: React.FC = () => (
  <Segment id="AnimatedTitle" category="عناوين" domain="anatomy" chapter="مشهد تجريبي">
    <AnimatedTitle
      title="الوظيفة التناسلية عند الرجل"
      subtitle="مقدمة إلى بنية الجهاز التناسلي"
      domain="anatomy"
      delay={6}
    />
  </Segment>
);

const SegChapterCard: React.FC = () => (
  <Segment id="ChapterCard" category="عناوين" domain="biology">
    <ChapterCard number="01" title="الوظيفة التناسلية" subtitle="المحور الأول — علوم الحياة والأرض" icon="testis" domain="biology" />
  </Segment>
);

const SegLowerThird: React.FC = () => (
  <Segment id="LowerThird" category="عناوين" domain="anatomy" chapter="تسميات">
    <div style={{ width: "60%", height: 220, borderRadius: RADIUS.l, background: COLORS.panel.fill, border: `1px solid ${COLORS.panel.border}` }} />
    <LowerThird title="البربخ (Épididyme)" subtitle="مخزن النطائف ومكان نضجها" icon="sperm" domain="anatomy" delay={16} />
  </Segment>
);

/* ============ الفئة: diagram ============ */

const SegSmartArrow: React.FC = () => (
  <Segment id="SmartArrow" category="مخططات" domain="anatomy" chapter="تسلسل" quiet>
    <div style={{ transform: "rotate(0deg)" }}>
      <SmartArrow direction="left" label="مسار النطائف" color={COLORS.domain.anatomy} length={340} delay={6} />
    </div>
  </Segment>
);

const SegDiagramLabel: React.FC = () => (
  <Segment id="DiagramLabel" category="مخططات" domain="anatomy" chapter="تشريح" quiet>
    <div
      style={{
        width: 460,
        height: 300,
        borderRadius: RADIUS.l,
        border: `3px solid ${COLORS.domain.anatomy}`,
        background: COLORS.bg.raised,
      }}
    />
    <DiagramLabel x={26} y={30} text="الحويصلة المنوية" term="Vésicule séminale" side="left" domain="anatomy" delay={14} />
    <DiagramLabel x={72} y={68} text="البروستات" term="Prostate" side="right" domain="hormone" delay={30} />
  </Segment>
);

const SegCalloutBadge: React.FC = () => (
  <Segment id="CalloutBadge" category="مخططات" chapter="نبرات">
    <div style={{ display: "flex", flexDirection: "column", gap: 28, alignItems: "center" }}>
      <CalloutBadge text="معلومة علمية موثقة" icon="lightbulb" tone="info" delay={4} />
      <CalloutBadge text="إجابة صحيحة — أحسنت" icon="check-circle" tone="success" delay={16} />
      <CalloutBadge text="انتبه: خطأ شائع" icon="alert-triangle" tone="warning" delay={28} />
      <CalloutBadge text="مثال: فيروس العوز المناعي" icon="virus" tone="danger" delay={40} />
    </div>
  </Segment>
);

const SegCounterStat: React.FC = () => (
  <Segment id="CounterStat" category="مخططات" domain="genetics" chapter="أرقام">
    <CounterStat to={64} suffix="يوماً" label="مدة تكوّن النطفة الواحدة" domain="genetics" delay={8} />
  </Segment>
);

const SegFormulaCard: React.FC = () => (
  <Segment id="FormulaCard" category="مخططات" domain="genetics" chapter="معادلات">
    <FormulaCard
      formula={<>2n &nbsp;→&nbsp; n + n</>}
      caption="الانقسام الاختزالي يخفض العدد الصبغي"
      domain="genetics"
      delay={6}
    />
  </Segment>
);

const SegQuizCard: React.FC = () => (
  <Segment id="QuizCard" category="مخططات" chapter="تقويم">
    <QuizCard
      question="أين توجد خلايا لايديغ المفرزة للتستوستيرون؟"
      options={["داخل الأنابيب المنوية", "بين الأنابيب المنوية", "داخل البربخ", "على الغمد الأبيض"]}
      correctIndex={1}
      revealAt={58}
      delay={4}
    />
  </Segment>
);

const SegTimeline: React.FC = () => (
  <Segment id="Timeline" category="مخططات" domain="genetics" chapter="محور زمني" quiet>
    <Timeline
      events={[
        { at: 0, label: "خلية جذرية", term: "Cellule souche", icon: "cell", domain: "genetics" },
        { at: 16, label: "منصفة I", term: "Spermatocyte I", domain: "genetics" },
        { at: 32, label: "منصفة II", term: "Spermatocyte II", domain: "genetics" },
        { at: 48, label: "نطفية", term: "Spermatide", domain: "hormone" },
        { at: 64, label: "نطفة ناضجة", term: "Spermatozoïde", icon: "sperm", domain: "biology" },
      ]}
      unit="يوم"
      domain="genetics"
      delay={4}
    />
  </Segment>
);

/* ============ الفئة: comparison ============ */

const SegComparisonSplit: React.FC = () => (
  <Segment id="ComparisonSplit" category="مقارنات" chapter="نطفة وبويضة">
    <ComparisonSplit
      a={{ title: "النطفة", points: ["صغيرة ومتحركة", "بلا احتياطي غذائي"], domain: "genetics", icon: <Icon name="sperm" size={54} color={COLORS.domain.genetics} static={true} /> }}
      b={{ title: "البويضة", points: ["كبيرة وثابتة", "غنية بالمحتوى الغذائي"], domain: "hormone", icon: <Icon name="ovum" size={54} color={COLORS.domain.hormone} static={true} /> }}
      delay={4}
    />
  </Segment>
);

/* ============ الفئة: charts ============ */

const SegBarChart: React.FC = () => (
  <Segment id="BarChart" category="رسوم بيانية" domain="hormone" chapter="قياسات" quiet>
    <BarChart
      data={[
        { label: "FSH", value: 8, unit: "UI/L" },
        { label: "LH", value: 12, unit: "UI/L" },
        { label: "Testostérone", value: 6.5, unit: "ng/mL" },
      ]}
      domain="hormone"
      height={520}
      delay={6}
    />
  </Segment>
);

const SegLineChart: React.FC = () => (
  <Segment id="LineChart" category="رسوم بيانية" domain="hormone" chapter="منحنيات" quiet>
    <LineChart
      points={[
        { x: "J1", y: 0.15 },
        { x: "J5", y: 0.4 },
        { x: "J9", y: 0.85 },
        { x: "J13", y: 1.0 },
        { x: "J17", y: 0.5 },
        { x: "J21", y: 0.2 },
        { x: "J28", y: 0.15 },
      ]}
      maxValue={1.2}
      domain="hormone"
      threshold={{ value: 0.9, label: "عتبة الإباضة" }}
      delay={6}
    />
  </Segment>
);

/* ============ الفئة: sync ============ */

const KINETIC_DEMO_WORDS = [
  { w: "الخصية", start: 0.3, end: 0.8 },
  { w: "عضو", start: 0.8, end: 1.2 },
  { w: "مزدوج", start: 1.2, end: 1.7 },
  { w: "الوظيفة:", start: 1.7, end: 2.2 },
  { w: "إنتاج", start: 2.3, end: 2.7 },
  { w: "النطائف", start: 2.7, end: 3.2 },
  { w: "وإفراز", start: 3.3, end: 3.7 },
  { w: "الهرمونات", start: 3.7, end: 4.3 },
];

const SegKineticText: React.FC = () => (
  <Segment id="KineticText" category="تزامن صوتي" domain="biology" chapter="كاريوكي">
    {/* بيانات نموذجية ثابتة — في الدرس الحقيقي تأتي من voice/sync.json (Unit 3) */}
    <KineticText words={KINETIC_DEMO_WORDS} domain="biology" />
  </Segment>
);

/* ============ الفئة: structure ============ */

const SegSceneShell: React.FC = () => (
  <Segment id="SceneShell" category="هيكل" domain="biology" chapter="فصل تجريبي">
    <CalloutBadge text="خلفية وشبكة وشريط تقدم وشارة فصل" icon="layers" tone="info" delay={10} />
  </Segment>
);

const SegSummaryMap: React.FC = () => (
  <Segment id="SummaryMap" category="هيكل" domain="biology" chapter="ملخص">
    <SummaryMap
      center="الوظيفة التناسلية"
      centerIcon="testis"
      domain="biology"
      branches={[
        { icon: "testis", label: "خصيتان", term: "Testicules" },
        { icon: "dna", label: "تكوّن النطائف", term: "Spermatogenèse" },
        { icon: "hormone", label: "تنظيم هرموني", term: "Régulation" },
        { icon: "sperm", label: "النطفة الناضجة", term: "Spermatozoïde" },
      ]}
      delay={4}
    />
  </Segment>
);

const SegEndCard: React.FC = () => (
  <Segment id="EndCard" category="هيكل" showProgress={false} showLogo={false}>
    <EndCard lessonTitle="الوظيفة التناسلية عند الرجل" nextLesson="الوظيفة التناسلية عند المرأة" />
  </Segment>
);

/* ============ الفئة: transitions ============ */

const SegTransitionStack: React.FC = () => (
  <Segment id="TransitionStack" category="انتقالات" chapter="انتقال" quiet>
    <div style={{ position: "relative", width: 900, height: 420 }}>
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          borderRadius: RADIUS.l,
          overflow: "hidden",
          border: `2px solid ${COLORS.panel.border}`,
        }}
      >
        <div style={{ flex: 1, background: COLORS.bg.surface }} />
        <div style={{ flex: 1, background: COLORS.bg.raised }} />
      </div>
      <TransitionStack kind="slide" direction="out" />
    </div>
  </Segment>
);

/* ============ الفئة: media ============ */

const SegIcon: React.FC = () => (
  <Segment id="Icon" category="وسائط" chapter="أيقونات">
    <div style={{ display: "flex", gap: 56, flexWrap: "wrap", justifyContent: "center" }}>
      <Icon name="dna" size={84} color={COLORS.domain.genetics} delay={2} />
      <Icon name="testis" size={84} color={COLORS.domain.anatomy} delay={10} />
      <Icon name="hormone" size={84} color={COLORS.domain.hormone} delay={18} />
      <Icon name="sperm" size={84} color={COLORS.domain.biology} delay={26} />
      <Icon name="microscope" size={84} color={COLORS.state.info} delay={34} />
      <Icon name="cell" size={84} color={COLORS.state.success} delay={42} />
    </div>
  </Segment>
);

/* ============ الفئة: effects ============ */

const SegFadeSlide: React.FC = () => (
  <Segment id="FadeSlide" category="مؤثرات حركة" domain="biology" chapter="دخول">
    <div style={{ display: "flex", gap: 48, alignItems: "flex-end" }}>
      <FadeSlide direction="up" delay={8}>
        <CalloutBadge text="انزلاق من الأسفل" icon="lightbulb" tone="info" />
      </FadeSlide>
      <FadeSlide direction="left" delay={18} distance={48}>
        <CalloutBadge text="انزلاق من اليسار" icon="arrow-left" tone="success" />
      </FadeSlide>
      <FadeSlide direction="down" delay={28}>
        <CalloutBadge text="انزلاق من الأعلى" icon="check-circle" tone="warning" />
      </FadeSlide>
    </div>
  </Segment>
);

const SegStaggerReveal: React.FC = () => (
  <Segment id="StaggerReveal" category="مؤثرات حركة" domain="anatomy" chapter="تتابع">
    <StaggerReveal gap={18} delay={8} direction="up" style={{ width: 860 }}>
      {["تحديد المشكلة البيولوجية", "صياغة الفرضية", "اختبار الفرضية بالتجربة", "استخلاص النتيجة"].map((t, i) => (
        <div
          key={i}
          style={{
            padding: "16px 28px",
            borderRadius: RADIUS.m,
            background: COLORS.panel.fill,
            border: `1px solid ${COLORS.panel.border}`,
            fontFamily: FONTS.body,
            fontSize: 30,
            color: COLORS.text.primary,
            direction: "rtl",
            display: "flex",
            gap: 16,
          }}
        >
          <span style={{ color: COLORS.brand.primary, fontWeight: 700 }}>{i + 1}.</span>
          <span>{t}</span>
        </div>
      ))}
    </StaggerReveal>
  </Segment>
);

const SegTypewriterText: React.FC = () => (
  <Segment id="TypewriterText" category="مؤثرات حركة" domain="biology" chapter="كشف نص">
    <div style={{ maxWidth: 1100, textAlign: "right" }}>
      <TypewriterText
        text="النطفة خلية تناسلية ذكرية أحادية الصيغة الصبغية."
        delay={10}
        framesPerChar={2}
        size={TEXT_SIZES.subtitle}
        font="heading"
        weight={700}
        align="right"
        dir="rtl"
      />
    </div>
  </Segment>
);

const SegDrawHighlight: React.FC = () => (
  <Segment id="DrawHighlight" category="مؤثرات حركة" domain="biology" chapter="تمييز">
    <div
      style={{
        fontFamily: FONTS.heading,
        fontSize: TEXT_SIZES.subtitle,
        color: COLORS.text.primary,
        direction: "rtl",
        lineHeight: 1.9,
        textAlign: "center",
        maxWidth: 1100,
      }}
    >
      {"الخصية غدة "}
      <DrawHighlight domain="biology" delay={18}>
        <span>مزدوجة الوظيفة</span>
      </DrawHighlight>
      {": خارجية وداخلية الإفراز."}
    </div>
  </Segment>
);

/* ============ المقدمة والخاتمة ============ */

const SegHeader: React.FC = () => (
  <SceneShell domain="biology" showProgress={false} showLogo={false}>
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 40 }}>
      <Img
        src={staticFile("assets/brand/logo-white.png")}
        alt="EDUAI"
        style={{ height: 150 }}
      />
      <AnimatedTitle title="معرض مكوّنات EDUAI" subtitle="23 مكوّناً ببيانات نموذجية" domain="biology" delay={10} />
    </div>
  </SceneShell>
);

const SegOutro: React.FC = () => (
  <SceneShell chapter="جاهزية الإنتاج" domain="biology">
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 56 }}>
      <CounterStat to={23} suffix="مكوّناً" label="متاحة لكل دروس SVT" domain="biology" delay={8} />
      <CalloutBadge text="npm run verify قبل كل تصدير" icon="check-circle" tone="success" delay={60} />
    </div>
  </SceneShell>
);

/* ---------- التجميع: قائمة القطاعات ثم حساب المدة تلقائياً ---------- */
const SEGMENTS: { key: string; frames: number; node: React.ReactNode }[] = [
  { key: "header", frames: 80, node: <SegHeader /> },
  { key: "AnimatedTitle", frames: 100, node: <SegAnimatedTitle /> },
  { key: "ChapterCard", frames: 100, node: <SegChapterCard /> },
  { key: "LowerThird", frames: 110, node: <SegLowerThird /> },
  { key: "SmartArrow", frames: 90, node: <SegSmartArrow /> },
  { key: "DiagramLabel", frames: 110, node: <SegDiagramLabel /> },
  { key: "CalloutBadge", frames: 110, node: <SegCalloutBadge /> },
  { key: "CounterStat", frames: 100, node: <SegCounterStat /> },
  { key: "FormulaCard", frames: 100, node: <SegFormulaCard /> },
  { key: "QuizCard", frames: 130, node: <SegQuizCard /> },
  { key: "Timeline", frames: 130, node: <SegTimeline /> },
  { key: "ComparisonSplit", frames: 110, node: <SegComparisonSplit /> },
  { key: "BarChart", frames: 110, node: <SegBarChart /> },
  { key: "LineChart", frames: 110, node: <SegLineChart /> },
  { key: "KineticText", frames: 160, node: <SegKineticText /> },
  { key: "SceneShell", frames: 90, node: <SegSceneShell /> },
  { key: "SummaryMap", frames: 120, node: <SegSummaryMap /> },
  { key: "EndCard", frames: 100, node: <SegEndCard /> },
  { key: "FadeSlide", frames: 100, node: <SegFadeSlide /> },
  { key: "StaggerReveal", frames: 130, node: <SegStaggerReveal /> },
  { key: "TypewriterText", frames: 140, node: <SegTypewriterText /> },
  { key: "DrawHighlight", frames: 110, node: <SegDrawHighlight /> },
  { key: "TransitionStack", frames: 60, node: <SegTransitionStack /> },
  { key: "Icon", frames: 100, node: <SegIcon /> },
  { key: "outro", frames: 110, node: <SegOutro /> },
];

export const EDUAI_STORIES_DURATION = SEGMENTS.reduce((n, s) => n + s.frames, 0);

export const EduaiStories: React.FC = () => (
  <Series>
    {SEGMENTS.map((s) => (
      <Series.Sequence key={s.key} durationInFrames={s.frames}>
        {s.node}
      </Series.Sequence>
    ))}
  </Series>
);
