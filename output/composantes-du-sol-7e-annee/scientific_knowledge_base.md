# Scientific Knowledge Base — composantes-du-sol-7e-annee

> Produit par : Scientific Expert (Étape 2 du workflow 14 étapes)
> Date : 2026-12-17
> Slug : composantes-du-sol-7e-annee
> Langue : ar + termes FR | Niveau : 7ème Année Fondamentale | Pays : Tunisie

## 1. Faits scientifiques validés

> Source unique : texte du manuel SVT 7ème EF pp.56-58 fourni verbatim par l'utilisateur.
> Toutes les confiances = **high** (vérification mot à mot). Aucun chiffre inventé.

| ID | Affirmation (AR) | Source | Scènes |
|----|------------------|--------|--------|
| F01 | التربة مزيج من عديد العناصر: مواد معدنية صلبة + عضوية + ماء وأملاح ذائبة + هواء | p.56 | S01,S03 |
| F02 | المواد المعدنية الصلبة (رمل/طين) ناتجة عن تفتيت الصخرة الأم | p.56 | S04 |
| F03 | كشف الرمل: خدوش على صفيحتين زجاجيتين عند الدلك | p.56 | S05,S16 |
| F04 | كشف الطين: عجينة لدنة بصب الماء على التربة | p.56 | S05 |
| F05 | المواد العضوية من تساقط الأوراق وبقايا الكائنات الميتة تكوّن الدبال | p.56 | S06 |
| F06 | كشف الدبال: تربة مسودّة + دخان أسود عند الحرق فوق النار | p.56 | S07 |
| F07 | الماء والأملاح الذائبة من تحلل الصخرة الأم وتفكيك المواد العضوية | p.56 | S08 |
| F08 | كشف الماء: بخار عند تسخين التربة في أنبوب | p.56 | S09 |
| F09 | كشف الأملاح: فوران بقطرات حمض كلور الماء | p.56 | S09 |
| F10 | نفاذ الهواء بالحرث والثقوب والحفر وجحور الحيوانات | p.56 | S10 |
| F11 | كشف الهواء: فقاعات هوائية من طوبة تربة في دورق ماء | p.56 | S11 |
| F12 | اختلاف الخصائص بالنسب والأحجام والتراص؛ الأنواع: دبّالية/كلسية/رملية/طينية | p.57 | S12,S17 |
| F13 | الطينية: حبيبات صغيرة متراصّة → نفاذية ضعيفة واستباقية عالية، صعبة الاستغلال | p.58 | S13,S16 |
| F14 | النفاذية = حجم الماء المسكوب ÷ زمن نفاذ الماء | p.58 note * | S14 |
| F15 | الاستباقية = حجم الماء المسكوب − حجم الماء النافذ | p.58 note ** | S15 |
| F16 | الكاشفات الستة ملخصة (خدوش، عجينة، دخان، بخار، فوران، فقاعات) | p.56 | S17 |

**Traçabilité** : chaque `factsUsed` du storyboard ∈ {F01..F16} ⊂ lesson.json → facts (vérifié par le Continuity Engine, 0 erreur).

## 2. Relations de cause à effet

- تفتيت الصخرة الأم → رمل وطين (F02)
- تساقط الأوراق + بقايا ميتة → دبال (F05)
- تحلل الصخرة الأم + تفكيك العضويات → ماء وأملاح ذائبة (F07)
- حرث/ثقوب/جحور → نفاذ الهواء (F10)
- حبيبات صغيرة متراصّة → نفاذية ضعيفة + استباقية عالية → صعبة الاستغلال (F13)

## 3. Terminologie validée

| Terme AR | Terme FR | Définition (manuel) | Première apparition |
|----------|----------|---------------------|---------------------|
| التربة | le sol | مزيج من عديد العناصر... | S01 |
| الرمل | le sable | مادة معدنية صلبة من تفتيت الصخرة الأم؛ كشفها الخدوش | S04 |
| الطين | l'argile | مادة معدنية صلبة من تفتيت الصخرة الأم؛ كشفها العجينة اللدنة | S04 |
| الدبّال | l'humus | مادة عضوية من أوراق وبقايا ميتة؛ كشفها الدخان الأسود | S06 |
| الأملاح المعدنيّة الذائبة | les sels minéraux dissous | من تحلل الصخرة والتفكيك؛ كشفها الفوران بالحمض | S08 |
| النّفاذيّة | la perméabilité | مدى سماح التربة بمرور الماء عبر مسامها؛ مسكوب ÷ زمن نفاذ | S13 |
| الاستباقيّة | la capacité de rétention en eau | مدى قدرة التربة على احتباس الماء؛ مسكوب − نافذ | S13 |
| التربة الطينيّة | le sol argileux | حبيبات صغيرة متراصّة؛ نفاذية ضعيفة، استباقية عالية | S12 |

Règle : terme FR entre parenthèses à la **première** occurrence vidéo uniquement.

## 4. Contradictions potentielles et résolutions

| Contradiction | Résolution |
|---------------|------------|
| « La terre = roche broyée » (conception spontanée) | Corrigée dès S01/S03 (F01) — misconception M01 |
| « Seul le sol sableux est difficile à exploiter » | Corrigée en S13 (F13) — misconception M02 |
| « L'eau du sol ne se mesure pas » | Corrigée en S14/S15 par les deux formules (F14/F15) — M03 |
| Typo source « حجم اماء المسكوب » (p.58) | Corrigée en « حجم الماء المسكوب » dans lesson.json (F15) |

## 5. Connaissance établie / hypothèse / modèle

- **Établi** : composition et détecteurs (pp.56-58), formules de mesure (notes * et **).
- **Modèle visuel** : les expériences sont des *simulations vectorielles* fidèles aux protocoles du manuel ; aucun résultat chiffré n'est ajouté.
- **Hypothèse** : aucune.

## 6. Décisions du Scientific Expert

- Aucune valeur numérique inventée dans les scènes S14/S15 (symboles verbaux uniquement).
- Sécurité : la mention « بإشراف الأستاذ » accompagne les scènes de feu/acide (S07, S09).

---
*Généré par : Scientific Expert — EDUAI Motion Studio v3.9*
*Statut : validé (16/16 faits tracés, confiance high)*
