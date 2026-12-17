import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { BadgePanel } from "../../components/BadgePanel";
import { KineticTitle } from "../../components/KineticTitle";
import { Characters } from "../../components/Characters";
import { ChatBubbles } from "../../components/ChatBubbles";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, DUR, EASING, SPACING, STAGGER, TEXT_SIZES, domainColor } from "../../theme";

/**
 * S02 — Accroche / Problématique « La structure du sol » (ar, RTL, 6,0 s / 180 images à 30 fps).
 *
 * Lecture visuelle (fiche approuvée, charte 2026 anti-slop v3.8) :
 *   Badge « البرنامج الرسمي التونسي » (Navy 85, filet Orange 30, fanion Orange 100 ≤ 2 %)
 *   en tête de colonne → question de l'élève en blanc 72 px soulignée Orange 100 (un seul accent fort)
 *   → duo enseignante-élève en cluster latéral (gauche, sens RTL) → bulle de réponse du tuteur IA
 *   (apparition 400 ms après la question) → question mot à mot (KineticTitle).
 * Aucun halo, aucune pulsation, aucun dégradé décoratif ; easing unique ease-out-expo.
 *
 * Animation (toutes durées en images depuis theme.ts) :
 *   badge       : entrée 0 → 8
 *   question    : cascade KineticTitle 10 → 46 (écart STAGGER = 6)
 *   personnages : entrée 16 → 24 (stagger 6)
 *   bulle IA    : entrée 22 → 30 (400 ms après le début de la question, frame 10 + 12 images)
 *   sortie      : slide 172 → 180 (transitions.out = slide)
 */
const BEATS = {
  fadeIn: DUR.micro,      // 8 images
  badgeAt: 0,
  questionAt: 10,
  charactersAt: 16,
  bubbleAt: 22,           // 400 ms après le début de la question (frame 10 + 12 images)
  exitAt: 172,
  exitFade: DUR.micro,    // 8 images
} as const;

const QUESTION_AR = "ما ?????? التربة؟ كيف تتعرف على كل ??????؟";
const AI_RESPONSE_AR = "تتمثل في المعادن والمواد العضوية والماء والهواء والكائنات الحية.";
const BADGE_TITLE_AR = "البرنامج الرسمي التونسي";
const BADGE_SUBTITLE_AR = "الرابع الثانوي — علوم الحياة والأرض";

export const S02Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const domainAccent = domainColor("geology"); // Orange 100 — accent domaine géologie (sol)

  return (
    <AbsoluteFill>
      <SceneShell
        chapter={null}
        domain="geology"
        dir="rtl"
        quiet
        showLogo={false}
        showProgress={false}
      >
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            height: "100%",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
            gap: SPACING.l,
          }}
        >
          {/* Badge en tête de colonne (droite en RTL) */}
          <BadgePanel
            title={BADGE_TITLE_AR}
            subtitle={BADGE_SUBTITLE_AR}
            domain="geology"
            delay={BEATS.badgeAt}
            dir="rtl"
          />

          {/* Question de l'élève — blanc 72 px, soulignée Orange 100 (un seul accent fort) */}
          <KineticTitle
            title={QUESTION_AR}
            align="center"
            size={TEXT_SIZES.title}
            color={COLORS.text.primary}
            delay={BEATS.questionAt}
            wordStagger={STAGGER}
            underline
            dir="rtl"
          />

          {/* Cluster latéral : duo enseignante-élève + bulle IA (côté gauche en RTL) */}
          <div
            style={{
              display: "flex",
              flexDirection: "column",
              alignItems: "flex-end",
              gap: SPACING.m,
            }}
          >
            <Characters
              delay={BEATS.charactersAt}
              stagger={STAGGER}
              size={100}
              style={{ alignSelf: "flex-end" }}
            />
            <ChatBubbles
              text={AI_RESPONSE_AR}
              delay={BEATS.bubbleAt}
              domain="geology"
              maxWidth={340}
              style={{ alignSelf: "flex-end", marginTop: 8 }}
            />
          </div>
        </div>
      </SceneShell>

      {/* transitions.in = fade : voile Navy qui se lève */}
      <TransitionStack kind="fade" direction="in" duration={BEATS.fadeIn} />

      {/* transitions.out = slide : panneau qui sort vers la gauche (RTL) */}
      <TransitionStack kind="slide" direction="out" duration={BEATS.exitFade} />
    </AbsoluteFill>
  );
};

export const S02_HOOK_META = {
  id: "la-structure-du-sol-s02-hook",
  durationInFrames: 180,
  component: S02Hook as unknown as React.FC<Record<string, unknown>>,
  description: "Accroche / Problématique — La structure du sol (6,0 s, ar, RTL)",
};

