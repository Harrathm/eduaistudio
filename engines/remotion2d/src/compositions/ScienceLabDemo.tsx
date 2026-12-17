import React from "react";
import { Series } from "remotion";
import { LabShell } from "../components/LabShell";
import { LeaderLabel } from "../components/LeaderLabel";
import { MeasurementCallout } from "../components/MeasurementCallout";
import { IndicatorVial } from "../components/IndicatorVial";
import { MoleculeInset } from "../components/MoleculeInset";
import { SpeedBadge } from "../components/SpeedBadge";
import { SCIENCE_LAB } from "../theme";

export const SCIENCE_LAB_DEMO_ID = "ScienceLabDemo";
export const SCIENCE_LAB_DEMO_DURATION = 300; // 10 s × 30 fps

const C = SCIENCE_LAB.colors;
const F = SCIENCE_LAB.fonts;
const S = SCIENCE_LAB.sizes;

const actTitle: React.CSSProperties = {
  position: "absolute",
  top: 24,
  left: 0,
  right: 0,
  textAlign: "center",
  fontFamily: F.display,
  fontWeight: 700,
  fontSize: S.title,
  letterSpacing: "-0.02em",
  color: C.ink,
  lineHeight: 1.1,
};

const actSubtitle: React.CSSProperties = {
  position: "absolute",
  top: 24 + S.title + 12,
  left: 0,
  right: 0,
  textAlign: "center",
  fontFamily: F.caption,
  fontWeight: 600,
  fontSize: S.subtitle,
  color: C.text.secondary,
};

/**
 * ScienceLabDemo — démonstration du profil alternatif Science Lab (10 s) :
 * paillasse claire, bécher étiqueté, virage de l'indicateur vers le magenta,
 * appel de mesure « 25.0 mL », badge de vitesse ×8 et inset molécule CPK en
 * rotation y. Trois plans en coupes franches (rythme démo labo).
 * Rendu : npx remotion render src/index.tsx ScienceLabDemo out/science-lab-demo.mp4 --crf=18
 */
export const ScienceLabDemo: React.FC = () => (
  <LabShell chapter="Profil Science Lab" showLogo dir="ltr">
    <Series>
      {/* Plan 1 — appareillage étiqueté (contour tracé + lignes de rappel) */}
      <Series.Sequence durationInFrames={105}>
        <div style={{ position: "absolute", inset: 0 }}>
          <div style={actTitle}>La réaction en action</div>
          <div style={actSubtitle}>Paillasse claire · verrerie étiquetée</div>
          <div style={{ position: "absolute", left: "10%", top: "24%" }}>
            <IndicatorVial width={300} delay={15} fill={0.55} flipAt={9999} showDrop={false} />
          </div>
          <LeaderLabel x={22.4} y={29.4} text="Ouverture" term="verre" side="right" length={150} delay={45} />
          <LeaderLabel x={22.4} y={41.4} text="Ménisque" term="niveau" side="right" length={170} delay={60} />
          <LeaderLabel x={22.4} y={49.6} text="Paroi en verre" side="right" length={150} delay={75} />
        </div>
      </Series.Sequence>

      {/* Plan 2 — virage de l'indicateur + appel de mesure + badge vitesse */}
      <Series.Sequence durationInFrames={105}>
        <div style={{ position: "absolute", inset: 0 }}>
          <div style={{ ...actTitle, fontSize: S.subtitle, top: 32 }}>Le virage de l’indicateur</div>
          <div style={{ position: "absolute", left: "10%", top: "14%" }}>
            <IndicatorVial
              width={300}
              delay={-30}
              fill={0.72}
              flipAt={30}
              flipFrames={30}
              scaleTicks={5}
            />
          </div>
          <LeaderLabel
            x={22.4}
            y={27.2}
            text="Changement de teinte"
            term="indicateur"
            side="right"
            length={170}
            delay={40}
            active
          />
          <MeasurementCallout
            x={410}
            top={294}
            bottom={419}
            value="25.0 mL"
            caption="volume mesuré"
            side="right"
            delay={55}
          />
          <div style={{ position: "absolute", right: 64, top: 110 }}>
            <SpeedBadge factor={8} delay={66} />
          </div>
        </div>
      </Series.Sequence>

      {/* Plan 3 — saut d'échelle : l'inset molécule (CPK, rotation y) */}
      <Series.Sequence durationInFrames={90}>
        <div style={{ position: "absolute", inset: 0 }}>
          <div style={{ position: "absolute", left: "8%", top: "20%" }}>
            <MoleculeInset
              atoms={[
                { el: "O", x: 0, y: -32 },
                { el: "H", x: -72, y: 24 },
                { el: "H", x: 72, y: 24 },
              ]}
              bonds={[
                { a: 0, b: 1 },
                { a: 0, b: 2 },
              ]}
              size={380}
              atomRadius={24}
              delay={10}
              caption="Molécule d’eau — H₂O"
            />
          </div>
          <LeaderLabel x={17.9} y={33.4} text="Oxygène" term="CPK" side="right" length={200} delay={30} />
          <div
            style={{
              position: "absolute",
              right: "6%",
              top: "28%",
              width: "42%",
              textAlign: "left",
            }}
          >
            <div
              style={{
                fontFamily: F.display,
                fontWeight: 700,
                fontSize: Math.round(S.title * 0.75),
                letterSpacing: "-0.02em",
                color: C.ink,
                lineHeight: 1.15,
              }}
            >
              Trois échelles, une réaction
            </div>
            <div
              style={{
                fontFamily: F.equation,
                fontWeight: 400,
                fontSize: S.equation,
                color: C.support,
                marginTop: 24,
                direction: "ltr",
              }}
            >
              cm → µm → nm
            </div>
            <div
              style={{
                fontFamily: F.caption,
                fontWeight: 600,
                fontSize: S.caption,
                color: C.text.secondary,
                marginTop: 16,
              }}
            >
              Bécher · cellule · molécule
            </div>
          </div>
        </div>
      </Series.Sequence>
    </Series>
  </LabShell>
);
