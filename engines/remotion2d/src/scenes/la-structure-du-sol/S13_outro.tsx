import React from 'react';
import { SceneShell } from '../../components/SceneShell';
import { TransitionStack } from '../../components/TransitionStack';
import { theme } from '../../theme';

export const S13Outro = () => (
  <SceneShell
    dir="rtl"
  >
    {/* Background: plain Navy 100 */}
    <div style={{ backgroundColor: theme.COLORS.bg.deep, width: '100%', height: '100%' }} />

    {/* CTA pill */}
    <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '70vh' }}>
      <div
        style={{
          backgroundColor: theme.COLORS.brand.primary,
          color: theme.COLORS.bg.deep,
          padding: `${theme.SPACING.m}px ${theme.SPACING.xl}px`,
          borderRadius: theme.RADIUS.pill,
          fontSize: `${theme.TEXT_SIZES.title}px`,
          textAlign: 'center',
        }}
      >
        اشترك — EDUAI Learning
      </div>
    </div>

    {/* Footer band */}
    <div style={{ position: 'absolute', bottom: 0, width: '100%', height: `${theme.SPACING.xl}px`, backgroundColor: theme.COLORS.bg.surface }} />

    {/* Transitions: fade in, none out */}
    <TransitionStack
      inTransition={{ type: 'fade', duration: 0.5 }}
      outTransition={{ type: 'none', duration: 0 }}
    />
  </SceneShell>
);