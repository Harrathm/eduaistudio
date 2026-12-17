import type React from "react";

/**
 * تعريف موحد لأي مشهد/تركيبة تُسجَّل في جذر Remotion.
 * المشاهد الجديدة تُضاف إلى src/scenes/index.ts (السجل المركزي).
 */
export interface SceneDefinition {
  /** معرف فريد بالصيغة: S03_anatomie أو EduaiDemo */
  id: string;
  /** مدة التركيبة بالإطارات */
  durationInFrames: number;
  /** مكوّن المشهد */
  component: React.FC<Record<string, unknown>>;
  /** خصائص افتراضية اختيارية */
  defaultProps?: Record<string, unknown>;
  /** وصف يظهر في docs/COMPONENTS.md والمخرجات */
  description?: string;
}
