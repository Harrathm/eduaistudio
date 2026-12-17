import React from "react";
import { AbsoluteFill, Series, useCurrentFrame } from "remotion";
import { AnimatedTitle } from "../components/AnimatedTitle";
import { CalloutBadge } from "../components/CalloutBadge";
import { CounterStat } from "../components/CounterStat";
import { DiagramLabel } from "../components/DiagramLabel";
import { EndCard } from "../components/EndCard";
import { FormulaCard } from "../components/FormulaCard";
import { Icon } from "../components/Icon";
import { LowerThird } from "../components/LowerThird";
import { QuizCard } from "../components/QuizCard";
import { SceneShell } from "../components/SceneShell";
import { SmartArrow } from "../components/SmartArrow";
import { SummaryMap } from "../components/SummaryMap";
import {COLORS, FONTS} from "../theme";

export const EDUAI_DEMO_ID = "EduaiDemo";
export const EDUAI_DEMO_DURATION = 600; // 20 ثانية × 30fps

/**
 * EduaiDemo — مشهد تجريبي يعرض كل مكونات المكتبة في سياق SVT واقعي.
 * شغّله: npx remotion studio ثم اختر EduaiDemo
 * صدّره: npx remotion render src/index.tsx EduaiDemo out/demo.mp4 --crf=18
 */

/* ---------- القطاع 1: عنوان + عدّاد (نمط Hook) ---------- */
const SegmentTitle: React.FC = () => (
  <SceneShell chapter="الوظيفة التناسلية عند الرجل" domain="biology">
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 64 }}>
      <AnimatedTitle
        title="الخصية (Testicule)"
        subtitle="مصنع إنتاج النطائف والهرمونات الذكرية"
        domain="biology"
        delay={6}
      />
      <CounterStat to={100} suffix="مليون" label="نطفة تُنتج يومياً تقريباً" domain="genetics" delay={40} />
    </div>
  </SceneShell>
);

/* ---------- القطاع 2: مخطط تشريحي بتسميات ---------- */
const SegmentDiagram: React.FC = () => (
  <SceneShell chapter="بنية الجهاز التناسلي" domain="anatomy" quiet>
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
      {/* جسم المخطط: شكل بدائي يمثل الخصية */}
      <div
        style={{
          width: 380,
          height: 380,
          borderRadius: "50%",
          border: `3px solid ${COLORS.domain.anatomy}`,
          background: COLORS.bg.raised,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        <Icon name="testis" size={190} color={COLORS.domain.anatomy} delay={10} />
      </div>
    </AbsoluteFill>

    <DiagramLabel x={14} y={22} text="البربخ" term="Épididyme" side="left" domain="anatomy" delay={18} />
    <DiagramLabel x={82} y={34} text="الأنابيب المنوية" term="Tubes séminifères" side="right" domain="anatomy" delay={30} />
    <DiagramLabel x={76} y={74} text="خلايا لايديغ البينية" term="Cellules de Leydig" side="right" domain="hormone" delay={42} />

    <div style={{ position: "absolute", bottom: 140, left: 120, transform: "rotate(0deg)" }}>
      <SmartArrow direction="left" label="مسار النطائف" color={COLORS.domain.anatomy} delay={54} />
    </div>

    <CalloutBadge
      text="حرارة أقل من الجسم بـ 2 إلى 3 درجات"
      icon="thermometer"
      tone="info"
      delay={70}
      size="s"
    />
    <LowerThird title="الخصية (Testicule)" subtitle="غدة تناسلية مزدوجة الوظيفة" icon="testis" domain="anatomy" delay={84} />
  </SceneShell>
);

/* ---------- القطاع 3: معادلة ---------- */
const SegmentFormula: React.FC = () => (
  <SceneShell chapter="تكوّن النطائف" domain="genetics">
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 56 }}>
      <FormulaCard
        formula={
          <>
            مشيج نطفي (2n) &nbsp;→&nbsp; منصفة I (2n) &nbsp;→&nbsp; منصفة II (n) &nbsp;→&nbsp; نطيفة (n)
          </>
        }
        caption="الانقسام الاختزالي (Méiose) يخفض العدد الصبغي إلى النصف"
        domain="genetics"
      />
      <CalloutBadge text="المدة الإجمالية: 64 يوماً تقريباً" icon="clock" tone="success" delay={50} />
    </div>
  </SceneShell>
);

/* ---------- القطاع 4: سؤال تقييمي ---------- */
const SegmentQuiz: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <SceneShell chapter="تقويم" domain="biology">
      <QuizCard
        question="أين تتفرغ خلايا لايديغ (Cellules de Leydig) المفرزة للتستوستيرون؟"
        options={[
          "داخل الأنابيب المنوية",
          "بين الأنابيب المنوية",
          "داخل البربخ",
          "على الغمد الأبيض",
        ]}
        correctIndex={1}
        revealAt={62}
      />
      {frame > 104 ? (
        <div style={{ position: "absolute", bottom: 60, fontFamily: FONTS.body, fontSize: 24, color: COLORS.text.muted }}>
          تذكر: سيرتولي داخل الأنابيب — لايديغ بينها
        </div>
      ) : null}
    </SceneShell>
  );
};

/* ---------- القطاع 5: خريطة ملخص ---------- */
const SegmentSummary: React.FC = () => (
  <SceneShell chapter="ملخص الدرس" domain="biology">
    <SummaryMap
      center="الوظيفة التناسلية عند الرجل"
      centerIcon="testis"
      domain="biology"
      branches={[
        { icon: "testis", label: "خصيتان في كيس الصفن", term: "Testicules" },
        { icon: "dna", label: "تكوّن النطائف", term: "Spermatogenèse" },
        { icon: "sperm", label: "نطفة: رأس + وسط + سوط", term: "Spermatozoïde" },
        { icon: "hormone", label: "تنظيم هرموني برجع سلبي", term: "Rétroaction" },
        { icon: "microscope", label: "دراسة مجهرية", term: "Observation" },
        { icon: "clock", label: "دورة مستمرة من البلوغ", term: "Puberté" },
      ]}
    />
  </SceneShell>
);

/* ---------- القطاع 6: الخاتمة ---------- */
const SegmentEnd: React.FC = () => (
  <SceneShell chapter={null} showProgress={false} showLogo={false}>
    <EndCard
      lessonTitle="الوظيفة التناسلية عند الرجل — الرابعة علوم تجريبية"
      nextLesson="الوظيفة التناسلية عند المرأة"
    />
  </SceneShell>
);

/* ---------- التجميع ---------- */
export const EduaiDemo: React.FC = () => {
  return (
    <Series>
      <Series.Sequence durationInFrames={100}>
        <SegmentTitle />
      </Series.Sequence>
      <Series.Sequence durationInFrames={100}>
        <SegmentDiagram />
      </Series.Sequence>
      <Series.Sequence durationInFrames={100}>
        <SegmentFormula />
      </Series.Sequence>
      <Series.Sequence durationInFrames={100}>
        <SegmentQuiz />
      </Series.Sequence>
      <Series.Sequence durationInFrames={100}>
        <SegmentSummary />
      </Series.Sequence>
      <Series.Sequence durationInFrames={100}>
        <SegmentEnd />
      </Series.Sequence>
    </Series>
  );
};
