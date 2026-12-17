import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { DiagramLabel } from '../../components/DiagramLabel';
import { MicroCamera } from '../../components/MicroCamera';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S04Diagram = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 (no gradient) */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Diagram: two glass plates side by side */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      {/* Left plate */}
      <div style={{ width: '45%', border: `1.5px solid ${theme.COLORS.bg.raised}`, position: 'relative' }}>
        <MicroCamera
          zoom={theme.MOTION.zoomMax}
          style={{ position: 'absolute', top: '10%', left: '10%' }}
        >
          <DiagramLabel
            text="خدش الصفيحتين"
            style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.label}px` }}
          />
        </MicroCamera>
      </div>

      {/* Right plate */}
      <div style={{ width: '45%', border: `1.5px solid ${theme.COLORS.bg.raised}`, position: 'relative' }}>
        <MicroCamera
          zoom={theme.MOTION.zoomMax}
          style={{ position: 'absolute', top: '10%', left: '10%' }}
        >
          <DiagramLabel
            text="الرمل: مادة معدنية صلبة"
            style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.title}px` }}
          />
        </MicroCamera>
      </div>
    </div>

    {/* Title at bottom */}
    <div style={{ textAlign: 'center', marginTop: '10%' }}>
      <DiagramLabel
        text="الرمل: مادة معدنية صلبة"
        style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.title}px` }}
      />
    </div>

    {/* Transitions: cut in and out */}
    <TransitionStack
      inTransition={{ type: 'cut', duration: 0.5 }}
      outTransition={{ type: 'cut', duration: 0.5 }}
    />
  </SceneShell>
);