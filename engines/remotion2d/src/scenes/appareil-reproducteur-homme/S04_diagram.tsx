import React from "react";
import { AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SceneShell } from "../../components/SceneShell";
import { DiagramLabel } from "../../components/DiagramLabel";
import { LowerThird } from "../../components/LowerThird";
import { TransitionStack } from "../../components/TransitionStack";
import { COLORS, EASING, SPACING } from "../../theme";

/**
 * S04 — Vue interne du petit bassin (diagram fr, LTR, 30,5 s / 915 images).
 *
 * Lecture visuelle (storyboard) : coupe sagittale schématique du petit bassin
 * en SVG, trait crème 4 px, remplissages navy clair. Repères : vessie en avant,
 * rectum en arrière. Les organes s'allument un à un, étiquette à trait fin et
 * ancre orange : testicules dans le scrotum, épididyme en coiffe, canal
 * déférent remontant, vésicule séminale derrière la vessie, prostate sous la
 * vessie, canal éjaculateur au confluent, urètre descendant. Un trajet orange
 * se trace de la production vers la sortie, vers la droite puis vers le bas.
 *
 * Mouvement : 8 étiquettes en stagger 6 (leader lines tracées) ; lower third
 * au début ; coupes internes à 0 s (bassin + repères), 4 s (testicules +
 * épididyme), 12 s (canal déférent, vésicules, prostate), 20 s (trajet
 * complet, tracé en ~20 images). Ease-out-expo. Transitions : fade / fade.
 */

const STROKE = COLORS.text.secondary;
const FILL = COLORS.panel.fill;
const ORANGE = COLORS.brand.primary;

/** Beats d'allumage des organes (images) — coupes internes 0 s / 4 s / 12 s / 20 s. */
const LIT = {
  vessie: 12,
  rectum: 24,
  testicule: 118,
  epididyme: 130,
  deferent: 358,
  vesicule: 364,
  prostate: 370,
  ejaculateur: 376,
  uretre: 598,
} as const;

const TRAJET_AT = 600;
const TRAJET_FRAMES = 24;

const litAt = (frame: number, beat: number) =>
  interpolate(frame, [beat, beat + 14], [0.3, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

/** Groupe d'organe : opacité relevée quand l'étiquette s'allume. */
const Organ: React.FC<{ o: number; children: React.ReactNode }> = ({ o, children }) => (
  <g opacity={o}>{children}</g>
);

export const S04Diagram: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const bassinIn = interpolate(frame, [0, 18], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const trajetT = interpolate(frame, [TRAJET_AT, TRAJET_AT + TRAJET_FRAMES], [0, 1], {
    easing: EASING,
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const o = {
    vessie: litAt(frame, LIT.vessie),
    rectum: litAt(frame, LIT.rectum),
    testicule: litAt(frame, LIT.testicule),
    epididyme: litAt(frame, LIT.epididyme),
    deferent: litAt(frame, LIT.deferent),
    vesicule: litAt(frame, LIT.vesicule),
    prostate: litAt(frame, LIT.prostate),
    ejaculateur: litAt(frame, LIT.ejaculateur),
    uretre: litAt(frame, LIT.uretre),
  };

  const organStroke = { stroke: STROKE, strokeWidth: 4, fill: FILL } as const;

  return (
    <AbsoluteFill>
      <SceneShell chapter="Vue d'ensemble : organes internes et externes" domain="biology" dir="ltr">
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            padding: `${SPACING.xxl}px ${SPACING.xl}px`,
          }}
        >
          {/* Planche anatomique 1240×800 + étiquettes ancrées en % */}
          <div style={{ position: "relative", width: 1240, height: 800, flexShrink: 0 }}>
            <svg width="1240" height="800" viewBox="0 0 1240 800" style={{ position: "absolute", inset: 0 }}>
              <g opacity={bassinIn}>
                {/* Contour du bassin (cavité pelvienne schématique) */}
                <path
                  d="M250,90 C180,300 200,520 330,660 C430,760 700,785 885,700 C1025,638 1085,480 1062,318 C1050,198 978,108 858,78 C680,55 420,60 250,90 Z"
                  fill={FILL}
                  fillOpacity={0.45}
                  stroke={STROKE}
                  strokeWidth={4}
                />
                {/* Rectum (repère arrière) */}
                <Organ o={o.rectum}>
                  <path
                    d="M300,150 C272,285 330,405 302,545 C292,600 315,640 345,665 L415,650 C390,560 398,430 380,300 C368,215 360,175 355,150 Z"
                    {...organStroke}
                  />
                </Organ>
                {/* Vessie (repère avant) */}
                <Organ o={o.vessie}>
                  <path
                    d="M640,150 C700,105 840,105 895,165 C935,210 930,285 880,325 C825,368 705,365 655,318 C615,280 605,195 640,150 Z"
                    {...organStroke}
                  />
                </Organ>
                {/* Vésicules séminales (derrière la vessie) */}
                <Organ o={o.vesicule}>
                  <ellipse cx="585" cy="372" rx="62" ry="26" transform="rotate(-32 585 372)" {...organStroke} />
                  <ellipse cx="640" cy="405" rx="62" ry="26" transform="rotate(-32 640 405)" {...organStroke} />
                </Organ>
                {/* Prostate (sous la vessie) */}
                <Organ o={o.prostate}>
                  <path
                    d="M660,360 C720,338 825,340 875,372 C900,405 888,455 830,472 C765,490 685,472 660,432 C645,405 642,375 660,360 Z"
                    {...organStroke}
                  />
                </Organ>
                {/* Canal éjaculateur (confluent, dans la prostate) */}
                <Organ o={o.ejaculateur}>
                  <path d="M690,392 L772,442" stroke={STROKE} strokeWidth={10} strokeLinecap="round" fill="none" />
                </Organ>
                {/* Urètre descendant */}
                <Organ o={o.uretre}>
                  <path
                    d="M772,452 C820,520 880,590 955,662 C975,682 1005,692 1035,688"
                    stroke={STROKE}
                    strokeWidth={9}
                    fill="none"
                    strokeLinecap="round"
                  />
                </Organ>
                {/* Canal déférent : remonte, passe par-dessus la vessie, redescend au confluent */}
                <Organ o={o.deferent}>
                  <path
                    d="M655,592 C560,520 455,430 440,300 C432,225 480,140 600,118 C680,104 760,150 740,230 C728,280 700,330 692,378"
                    stroke={STROKE}
                    strokeWidth={7}
                    fill="none"
                    strokeLinecap="round"
                  />
                </Organ>
                {/* Scrotum + testicules (couple d'ellipses) + épididyme en coiffe */}
                <Organ o={o.testicule}>
                  <ellipse cx="700" cy="662" rx="158" ry="112" {...organStroke} />
                  <ellipse cx="686" cy="652" rx="64" ry="50" transform="rotate(-14 686 652)" {...organStroke} />
                  <ellipse cx="726" cy="646" rx="64" ry="50" transform="rotate(-14 726 646)" {...organStroke} />
                </Organ>
                <Organ o={o.epididyme}>
                  <path
                    d="M632,618 C640,578 680,566 716,578 C744,587 756,606 752,628"
                    stroke={STROKE}
                    strokeWidth={12}
                    fill="none"
                    strokeLinecap="round"
                  />
                </Organ>
                {/* Trajet orange : production → maturation → transport → sortie (tracé à 20 s) */}
                <path
                  d="M662,600 C565,522 458,432 443,302 C435,228 483,143 602,121 C682,107 762,152 742,231 C730,281 702,331 694,378 L772,442 C800,478 840,540 905,612 C945,656 995,686 1035,688"
                  fill="none"
                  stroke={ORANGE}
                  strokeWidth={6}
                  strokeLinecap="round"
                  pathLength={100}
                  strokeDasharray={100}
                  strokeDashoffset={100 * (1 - trajetT)}
                />
              </g>
            </svg>

            {/* Étiquettes — 8 ancres, groupes 0 s / 4 s / 12 s / 20 s, stagger 6 */}
            <DiagramLabel x={35} y={24} text="Canal déférent" side="left" linkLength={110} delay={358} />
            <DiagramLabel x={28} y={44} text="Rectum" side="left" linkLength={110} delay={24} />
            <DiagramLabel x={48} y={51} text="Vésicule séminale" side="left" linkLength={105} delay={364} />
            <DiagramLabel x={53} y={75} text="Épididyme" side="left" linkLength={110} delay={130} />
            <DiagramLabel x={69} y={24} text="Vessie" side="right" linkLength={90} delay={12} />
            <DiagramLabel x={68} y={52} text="Prostate" side="right" linkLength={100} delay={370} />
            <DiagramLabel x={76} y={72} text="Urètre" side="right" linkLength={90} delay={598} />
            <DiagramLabel x={60} y={82} text="Testicule" side="right" linkLength={100} delay={118} />
          </div>
        </div>

        <LowerThird
          title="Vue interne du petit bassin"
          subtitle="Organes internes et externes"
          icon="testis"
          side="left"
          delay={6}
        />
      </SceneShell>

      <TransitionStack kind="fade" direction="in" duration={8} />
      <Sequence
        from={durationInFrames - 8}
        durationInFrames={8}
        layout="none"
        name="Sortie — fondu"
      >
        <TransitionStack kind="fade" direction="out" duration={8} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const S04_DIAGRAM_META = {
  id: "appareil-reproducteur-homme-s04-diagram",
  durationInFrames: 915,
  component: S04Diagram as unknown as React.FC<Record<string, unknown>>,
  description: "Vue interne du petit bassin — diagram (30,5 s)",
};
