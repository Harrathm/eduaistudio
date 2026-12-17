import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { ComparisonSplit } from '../../components/ComparisonSplit';
import { CounterStat } from '../../components/CounterStat';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S11Comparison = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Comparison: water retention */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <ComparisonSplit
        leftLabel="الرمل"
        rightLabel="الطين"
        leftValue="يحتفل بقليل"
        rightValue="يحتفل بكثير"
        style={{ width: '80%', height: '70vh' }}
      />
    </div>

    {/* CounterStat for retention */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '20vh' }}>
      <CounterStat
        label="الاستباقية"
        value="الطين يحتفظ بماء أكثر من الرمل"
        style={{ color: theme.COLORS.brand.primary }}
      />
    </div>

    {/* Transitions: cut in, fade out */}
    <TransitionStack
      inTransition={{ type: 'cut', duration: 0.5 }}
      outTransition={{ type: 'fade', duration: 0.5 }}
    />
  </SceneShell>
);