import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { ComparisonSplit } from '../../components/ComparisonSplit';
import { CounterStat } from '../../components/CounterStat';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S10Comparison = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Comparison: two pans side by side */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <ComparisonSplit
        leftLabel="الرمل"
        rightLabel="الطين"
        leftValue="سريع"
        rightValue="بطيء"
        style={{ width: '80%', height: '70vh' }}
      />
    </div>

    {/* CounterStat for permeability */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '20vh' }}>
      <CounterStat
        label="النفةذية"
        value="الرمل أسرع من الطين"
        style={{ color: theme.COLORS.brand.primary }}
      />
    </div>

    {/* Transitions: zoom in, cut out */}
    <TransitionStack
      inTransition={{ type: 'zoom', duration: 0.5 }}
      outTransition={{ type: 'cut', duration: 0.5 }}
    />
  </SceneShell>
);