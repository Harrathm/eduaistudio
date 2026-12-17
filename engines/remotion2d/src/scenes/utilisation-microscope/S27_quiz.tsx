import React from "react";
import { AbsoluteFill } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { QuizCard } from "../../components/QuizCard";
import { CalloutBadge } from "../../components/CalloutBadge";
import { SPACING, TEXT_SIZES } from "../../theme";
import { Fade, Headline } from "./kit";

/**
 * S27 — اختبار الفهم (25 ث / 750 إطاراً): QuizCard — الصورة ضبابية بعد
 * الانتقال إلى الكبيرة: الجواب الضابط الصغير، يُكشف عند نطقه (~f450)،
 * مع قاعدة السلامة الثانية عن الضابط الكبير.
 */
export const S27Quiz: React.FC = () => {
  return (
    <SceneShell chapter={null} domain="biology">
      <Fade outFrames={16}>
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center" }}>
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: SPACING.l, direction: "rtl" }}>
            <Headline title="اختبر نفسك: أي ضابط للتوضيح؟" kicker="اختبار الفهم" align="center" delay={2} size={TEXT_SIZES.title - 10} />
            <QuizCard
              question="الصورة ضبابية بعد الانتقال إلى العدسة الكبيرة: أي ضابط يوضحها؟"
              options={["الضابط الكبير", "الضابط الصغير", "المرآة", "القرص المعدني"]}
              correctIndex={1}
              revealAt={450}
              delay={30}
              explanation="التوضيح الدقيق بالضابط الصغير فقط"
            />
            <CalloutBadge text="لا تستعمل الضابط الكبير أبداً مع العدسات الأكبر" icon="alert-triangle" tone="warning" delay={580} />
          </div>
        </AbsoluteFill>
      </Fade>
    </SceneShell>
  );
};

export const S27_QUIZ_META = {
  id: "utilisation-microscope-s27-quiz",
  durationInFrames: 750,
  component: S27Quiz as unknown as React.FC<Record<string, unknown>>,
  description: "Quiz : image floue après la grande lentille — quel bouton pour clarifier ? — quiz (25 s)",
};
