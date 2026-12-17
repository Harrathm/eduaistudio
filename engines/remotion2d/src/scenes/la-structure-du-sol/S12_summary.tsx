import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { ChipRow } from '../../components/ChipRow';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S12Summary = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Summary card: 5 components of soil */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <ChipRow
        items={['الرمل', 'الطين', 'الهوموس', 'الأملاح', 'الماء والهواء']}
        style={{ color: theme.COLORS.text.primary, fontSize: `${theme.TEXT_SIZES.label}px` }}
      />
    </div>

    {/* Title */}
    <div style={{ textAlign: 'center', marginTop: '10%' }}>
      <ChipRow
        items={['التربة: 5 مكونات قابلة للاختبار']}
        style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.title}px` }}
      />
    </div>

    {/* Transitions: fade in, fade out */}
    <TransitionStack
      inTransition={{ type: 'fade', duration: 0.5 }}
      outTransition={{ type: 'fade', duration: 0.5 }}
    />
  </SceneShell>
);