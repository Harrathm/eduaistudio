import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { NodeFlow } from '../../components/NodeFlow';
import { MicroCamera } from '../../components/MicroCamera';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S09Process = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Process: air in soil */}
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

    {/* Transitions: cut in, zoom out */}
    <TransitionStack
      inTransition={{ type: 'cut', duration: 0.5 }}
      outTransition={{ type: 'zoom', duration: 0.5 }}
    />
  </SceneShell>
);