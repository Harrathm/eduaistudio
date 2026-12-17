import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { NodeFlow } from '../../components/NodeFlow';
import { InsetVignette } from '../../components/InsetVignette';
import { MicroCamera } from '../../components/MicroCamera';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S03Concept = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Concept: soil sample with magnifying glass */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <div style={{ width: '70%', position: 'relative' }}>
        <NodeFlow
          elementCount={4}
          stagger={theme.STAGGER}
          easing={theme.EASING}
          style={{ position: 'absolute', top: '10%', left: '10%' }}
        >
          <MicroCamera
            zoom={theme.MOTION.zoomMax}
            style={{ position: 'absolute', top: '10%', left: '10%' }}
          />
        </NodeFlow>
      </div>
    </div>

    {/* Title */}
    <div style={{ textAlign: 'center', marginTop: '10%' }}>
      <InsetVignette
        text="عينة التربة: مزيج من مواد"
        style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.title}px` }}
      />
    </div>

    {/* Transitions: slide in, cut out */}
    <TransitionStack
      inTransition={{ type: 'slide', duration: 0.5 }}
      outTransition={{ type: 'cut', duration: 0.5 }}
    />
  </SceneShell>
);