import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { DiagramLabel } from '../../components/DiagramLabel';
import { MicroCamera } from '../../components/MicroCamera';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S05Diagram = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Diagram: argile avec eau ajoutée */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <div style={{ width: '60%', position: 'relative' }}>
        <MicroCamera
          zoom={theme.MOTION.zoomMax}
          style={{ position: 'absolute', top: '10%', left: '10%' }}
        >
          <DiagramLabel
            text="إضافة الماء إلى الطين"
            style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.label}px` }}
          />
        </MicroCamera>
      </div>
    </div>

    {/* Title */}
    <div style={{ textAlign: 'center', marginTop: '10%' }}>
      <DiagramLabel
        text="الطين: عجينة بلاستيكية مع الماء"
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