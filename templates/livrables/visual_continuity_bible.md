# Visual Continuity Bible — {{slug}}

**Livrable du Visual Continuity Director** — Étape du pipeline v3.9  
**Généré le** : {{generatedAt}}  
**Leçon** : {{lessonId}} — {{title}}  
**Format** : {{format}}

---

## 1. Jeton de thème utilisés

| Jeton | Valeur | Origine |
|-------|--------|---------|
{{theme_tokens_table}}

---

## 2. Éléments visuels récurrents

| ID | Concept | Type | Couleur (jeton) | Valeur | Forme / style | Position | Proportions | Mouvement | Scènes |
|----|---------|------|-----------------|--------|---------------|----------|-------------|-----------|--------|
{{elements_table}}

Pour chaque élément :
- **{{V01}}** — {{concept_V01}} : {{formStyle_V01}}. Couleur {{colorToken_V01}} ({{colorValue_V01}}). Position {{position_V01}}, proportions {{proportions_V01}}. Mouvement {{movement_V01}}. Apparaît dans les scènes {{scenes_V01}}. Contrainte : {{continuityConstraint_V01}}.
{{elements_detail}}

---

## 3. Motifs interdits (charte v3.8 anti-slop)

Les motifs suivants sont **jamais autorisés** dans cette bible :
{{forbidden_motifs}}

- glow, pulsation, halo, dégradé décoratif, transparence de panneau, ombre lumineuse, vignette, vert hors palette.

---

## 4. Règles de continuité visuelle

- Chaque élément Vxx conserve la **même couleur (jeton)**, la **même forme** et les **mêmes proportions** dans toutes les scènes où il apparaît.
- Un élément Vxx ne peut être introduit que dans une scène et doit être réutilisé (pas redéfini) dans les scènes suivantes.
- La couleur doit toujours provenir d'un jeton de `eduai.theme.json` — jamais un hex libre.
- Un seul accent Orange 100 (#FF6B2B) fort par écran (règle `unSeulAccent`).
- Pas de glow, pas de pulsation, pas de boucle d'attention (règle `noPulse` / anti-slop v3.8).

---

## 5. Notes

{{notes}}

---

*Gabarit v3.9 — EDUAI Motion Studio. La bible visuelle est consommée par le Continuity Engine (incoming_context des scènes) et par les moteurs de construction (Remotion, Manim, Blender).*
