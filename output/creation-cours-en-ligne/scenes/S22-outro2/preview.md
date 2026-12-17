# S22 — Écran de fin et abonnement

| الحقل | القيمة |
|---|---|
| النوع | outro |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 5.0 ث (150 إطاراً) |
| الانتقال | fade ← في / none ← خارج |

## الوصف البصري

Écran de fin EDUAI Learning, logo blanc complet + rappel du chapitre, pastille CTA orange #FF6B2B pleine « Abonnez-vous » avec texte Navy 100 (contraste net), bandeau de pied « Sciences de la vie et de la Terre » et URL eduai.learning (hauteur ≤ 12 %), fond Navy.

## التصميم (design v2 — اللوحة 06)

> عناصر: ctaPill · characters|mascot · tabletDashboard · footerBand

Retour sobre : logo blanc complet + rappel chapitre/niveau ; la preuve de valeur (tablette notée ou mascotte) en appui discret ; l'unique pastille CTA Orange 100 « Abonne-toi » à texte navy ; bandeau de pied calligraphié علوم الحياة والأرض + icônes plateforme + URL. Fondu propre, arrêt net.

## ملاحظات الحركة

Fondu propre et arrêt net sur l'écran de fin, pas de halo, pas de dégradé décoratif, fin nette à 120 s.

## النص على الشاشة

> Abonnez-vous — EDUAI Learning

المصطلحات الفرنسية: —

## التعليق الصوتي

> Abonnez-vous à EDUAI Learning pour tous les prochains chapitres.

##elements

- مكوّنات: EndCard, AnimatedTitle
- أيقونات: —

## Note obligatoire

**sync-check completed**: OK — CTA scene, no word-level sync required. EndCard format, audio text "Abonnez-vous à EDUAI Learning pour tous les prochains chapitres." verified against voice.json S22 words. No BEATS constants defined for EndCard.

## Preuve de sync — calage général

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Abonnez-vous|0.75 → -2s|0|OK|
|still +0.3s|Abonnez-vous|0.75 +0.3s|22|OK|

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S22_outro.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S22-outro2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S22-outro2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S22-outro2/preview-still-mid.png` (frame 75)
- Preuve stills : `sync-proof-Abonnez-vous-m2.png` (frame 0), `sync-proof-Abonnez-vous-p03.png` (frame 22)

## Liste des vérifications avant status=final

- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة arbeiten (previewCommand)