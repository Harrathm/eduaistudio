import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { NodeFlow } from '../../components/NodeFlow';
import { InsetVignette } from '../../components/InsetVignette';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S06Process = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* Process: humus burning */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '80vh' }}>
      <div style={{ width: '70%', position: 'relative' }}>
        <NodeFlow
          elementCount={4}
          stagger={theme.STAGGER}
          easing={theme.EASING}
          style={{ position: 'absolute', top: '10%', left: '10%' }}
        >
          <InsetVignette
            text="الهوموس: مادة عضوية، دخان أسود"
            style={{ color: theme.COLORS.brand.primary, fontSize: `${theme.TEXT_SIZES.title}px` }}
          />
        </NodeFlow>
      </div>
    </div>

    {/* Transitions: cut in and out */}
    <TransitionStack
      inTransition={{ type: 'cut', duration: 0.5 }}
      outTransition={{ type: 'cut', duration: 0.5 }}
    />
  </SceneShell>
);