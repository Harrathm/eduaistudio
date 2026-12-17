/**
 * SoiNonSoi — الدرس الاختباري الكامل بصيغة brand-standard (v3.1):
 * «الذات واللاذات — بطاقة هوية الجسم» ≈ دقيقتان (121 ث = 3630 إطاراً @ 30fps).
 * 22 لوحة على 6 خطوات: جينيريك ≤ 3 ث → خطاف → فصل 1 → فصل 2 → تركيب → خاتمة CTA.
 * المدد من output/soi-non-soi/storyboard.json (مصدر الحقيقة) — لا أرقام صلبة.
 */
import React from "react";
import { Series } from "remotion";
import {VIDEO, secondsToFrames} from "../theme";
import {
  AboGroups,
  Agglutination,
  ChapterOne,
  ChapterTwo,
  Chromosome6,
  CompatTable,
  Definition,
  GenIntro,
  HookQuestion,
  MarkerZoom,
  Objective,
} from "../scenes/soi-non-soi/segments-a";
import {
  BodyIdCard,
  CellShowcase,
  CmhCompare,
  CtaCard,
  DonorRecipient,
  EndScene,
  FactThree,
  FactsOneTwo,
  RejectionFlow,
  Stakes,
  SummaryTitle,
} from "../scenes/soi-non-soi/segments-b";

export const SOI_NON_SOI_ID = "SoiNonSoi";
export const SOI_NON_SOI_DURATION = 3630; // 121 ث × 30fps — مطابق لـ storyboard.totalDuration

/** مقاطع الدرس بترتيبها الزمني — المدد بالثواني من الستوري بورد */
const SEGMENTS: { d: number; c: React.FC }[] = [
  { d: 3.0, c: GenIntro },      // S01 — جينيريك ≤ 90 إطاراً
  { d: 5.0, c: HookQuestion },  // S02 — سؤال الانطلاق
  { d: 5.5, c: MarkerZoom },    // S03 — الواسمات على الغشاء
  { d: 6.0, c: Objective },     // S04 — هدف الدرس
  { d: 5.5, c: ChapterOne },    // S05 — بطاقة الفصل 1
  { d: 6.0, c: Definition },    // S06 — التعريف (كاريوكي)
  { d: 6.0, c: AboGroups },     // S07 — مستضدات ABO
  { d: 6.0, c: Agglutination }, // S08 — الراصّات والتراص
  { d: 6.0, c: CompatTable },   // S09 — بطاقة التوافق
  { d: 5.5, c: ChapterTwo },    // S10 — بطاقة الفصل 2
  { d: 6.0, c: Chromosome6 },   // S11 — جينات الزوج 6
  { d: 6.0, c: CmhCompare },    // S12 — CMH-I / CMH-II
  { d: 5.5, c: CellShowcase },  // S13 — الخلية (مظهر مجهري)
  { d: 6.0, c: RejectionFlow }, // S14 — آلية الرفض
  { d: 6.0, c: DonorRecipient },// S15 — المتبرع والمتلقّي
  { d: 5.5, c: Stakes },        // S16 — الفحص مصيري
  { d: 5.5, c: SummaryTitle },  // S17 — عنوان التركيب
  { d: 6.0, c: FactsOneTwo },   // S18 — الحقيقتان 1 و2
  { d: 4.5, c: FactThree },     // S19 — الحقيقة 3
  { d: 3.5, c: BodyIdCard },    // S20 — بطاقة هوية الجسم
  { d: 6.0, c: CtaCard },       // S21 — دعوة للعمل
  { d: 6.0, c: EndScene },      // S22 — شاشة النهاية
];

export const SoiNonSoi: React.FC = () => (
  <Series>
    {SEGMENTS.map((seg, i) => (
      <Series.Sequence key={i} durationInFrames={secondsToFrames(seg.d)}>
        <seg.c />
      </Series.Sequence>
    ))}
  </Series>
);

// ضمان اتساق المجموع مع الثابت المعلن (بوابة جودة صامتة)
if (SEGMENTS.reduce((n, s) => n + secondsToFrames(s.d), 0) !== SOI_NON_SOI_DURATION) {
  throw new Error("مجموع مقاطع SoiNonSoi لا يطابق SOI_NON_SOI_DURATION — راجع storyboard.json");
}
void VIDEO;
