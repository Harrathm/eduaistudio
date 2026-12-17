import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { SCIENCE_LAB, SPACING, alpha, slColor } from "../theme";

/**
 * LabShell — conteneur de scène du profil Science Lab (paillasse claire).
 *
 * Fond plat #EDF4F1 + filet de réflexion de la paillasse à 70,3 % de la
 * hauteur (jamais de dégradé ni de grain — anti-slop v3.8), pastille de
 * chapitre à filet ink, logo officiel noir en LTR, barre de progression en
 * support (le magenta reste réservé au changement). La profondeur vient des
 * aplats (raised → band → sunken) et des filets — jamais d'un effet.
 *
 * À utiliser comme couche la plus éloignée de tout scène du profil.
 */
export const LabShell: React.FC<{
  children: React.ReactNode;
  /** Nom du chapitre affiché dans la pastille — null = sans pastille */
  chapter?: string | null;
  /** Barre de progression inférieure */
  showProgress?: boolean;
  /** Logo officiel de la chaîne (variante noire, coin supérieur) */
  showLogo?: boolean;
  /** Direction du plan (ltr par défaut — profil fr/en) */
  dir?: "rtl" | "ltr";
  /** Mode concentré : masque le filet de réflexion (diagrammes denses) */
  quiet?: boolean;
}> = ({ children, chapter = null, showProgress = true, showLogo = true, dir = "ltr", quiet = false }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, height } = useVideoConfig();
  const progress = durationInFrames > 1 ? frame / (durationInFrames - 1) : 0;
  const C = SCIENCE_LAB.colors;
  const F = SCIENCE_LAB.fonts;
  const R = SCIENCE_LAB.radius;
  const logoH = Math.min(Math.round(height * 0.055), 60);
  const bandY = (SCIENCE_LAB.surfaces.reflectionBandYPercent / 100) * height;
  const isLtr = dir === "ltr";

  return (
    <AbsoluteFill
      style={{
        backgroundColor: slColor("background"),
        direction: dir,
        fontFamily: F.body,
        color: C.text.primary,
      }}
    >
      {/* Filet de réflexion de la paillasse — deux aplats, zéro effet */}
      {quiet ? null : (
        <>
          <div
            style={{
              position: "absolute",
              top: bandY,
              left: 0,
              right: 0,
              height: 2,
              backgroundColor: C.surface.band,
            }}
          />
          <div
            style={{
              position: "absolute",
              top: bandY + 2,
              left: 0,
              right: 0,
              bottom: 0,
              backgroundColor: alpha(C.surface.sunken, 0.55),
            }}
          />
        </>
      )}

      {/* Pastille de chapitre — filet ink plat, point d'accent = le actif */}
      {chapter ? (
        <div
          style={{
            position: "absolute",
            top: SPACING.m,
            ...(isLtr ? { left: SPACING.xl } : { right: SPACING.xl }),
            display: "flex",
            alignItems: "center",
            gap: SPACING.s,
            padding: `${SPACING.xs + 2}px ${SPACING.m}px`,
            borderRadius: R.pill,
            background: C.surface.raised,
            border: `1.5px solid ${C.ink}`,
            fontSize: 26,
            fontFamily: F.label,
            fontWeight: 700,
            color: C.text.primary,
          }}
        >
          <span
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              backgroundColor: C.accent,
            }}
          />
          {chapter}
        </div>
      ) : null}

      {/* Logo officiel de la chaîne — variante noire sur paillasse claire */}
      {showLogo ? (
        <Img
          src={staticFile("assets/brand/logo-black.png")}
          alt="EDUAI"
          style={{
            position: "absolute",
            top: SPACING.m,
            ...(isLtr ? { right: SPACING.xl } : { left: SPACING.xl }),
            height: logoH,
            width: "auto",
            opacity: 0.75,
            zIndex: 30,
          }}
        />
      ) : null}

      {/* Zone de contenu — marges de sécurité */}
      <AbsoluteFill
        style={{
          padding: `${SPACING.xxl}px ${SPACING.xl}px ${SPACING.xxl + 24}px`,
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        {children}
      </AbsoluteFill>

      {/* Progression — rail band + remplissage support (jamais l'accent) */}
      {showProgress ? (
        <div
          style={{
            position: "absolute",
            bottom: 0,
            left: 0,
            right: 0,
            height: 6,
            backgroundColor: C.surface.band,
          }}
        >
          <div
            style={{
              height: "100%",
              width: `${progress * 100}%`,
              backgroundColor: C.support,
            }}
          />
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
