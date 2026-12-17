# قالب تقرير المراجعة (Review Report)

> يملؤه scientific-reviewer بعد فحص كل شيء. لا تسلّم تقريراً بلا قرار صريح.

# تقرير المراجعة — {slug}

- **التاريخ**: {اليوم}
- **النطاق**: lesson.json + storyboard.json + voiceover.md + {n} مجلد مشاهد
- **نتيجة validate.py**: ناجح / فاشل (التفاصيل أعلات في التنفيذ)

## القرار

> **{مقبول / يحتاج تعديلات}**

## جدول الملاحظات

| المشهد | البند | الخطورة | الوصف | الإصلاح المقترح |
|---|---|---|---|---|
| S06 | دقة علمية | عالية | … | … |
| S04 | لغة/RTL | متوسطة | … | … |
| S11 | توقيت | منخفضة | … | … |

## نتائج المحاور (نسبة الاجتياز)

| المحور | النتيجة | ملاحظة |
|---|---|---|
| الدقة العلمية | …% | … |
| اللغة والاتجاه | …% | … |
| التوقيت | …% | … |
| البصريات | …% | … |
| الهندسة (scene.json) | …% | … |

## أهم ثلاث ملاحظات للمخرج البشري

1. …
2. …
3. …

## إن كان القرار «يحتاج تعديلات»

الحد الأدنى المطلوب قبل إعادة المراجعة:

- [ ] {تعديل إلزامي 1}
- [ ] {تعديل إلزامي 2}

> بعد التنفيذ عبر الوكلاء المختصين، أعد `/review`.

---

## Trois passes du reviewer (v3.9)

| Passe | Scope | Reviewer | Statut | Notes |
|-------|-------|----------|--------|-------|
| Passe 1 | Script / documents (lesson.json, blueprints) | | | |
| Passe 2 | Storyboard + continuité (storyboard.json, continuity.json, bible) | | | |
| Passe 3 | Rendu final (vidéo assemblée) | | | |

> Toute correction de haute gravité (`severity: high`) doit faire l'objet d'une re-review (`reReviewRequired: true`) avant approbation.

## Registre de corrections (QA Register)

| ID | Passe | Scène | Gravité | Statut | Description | Re-review | Re-reviewé par | Date |
|----|-------|-------|---------|--------|-------------|-----------|----------------|------|
| C01 | 1 | S02 | high | open | … | true | | |
| C02 | 2 | S05 | medium | open | … | false | | |
| C03 | 3 | S08 | low | open | … | false | | |

## Règle de veto (règle impérative)

| Champ | Valeur |
|-------|--------|
| Veto appliqué | vrai / faux |
| Raison du veto | … |
| Scène concernée | Sxx |
| Fait concerné | Fxx |

> Si `vetoApplied: true`, le statut est **rejected** quel que soit le score. Une erreur scientifique majeure ou une contradiction pédagogique fondamentale entraîne le rejet total.

## Score qualité (100 points)

| Critère | Score | Max | Source (code / reviewer / mixed) | Justification | Scènes |
|---------|-------|-----|----------------------------------|---------------|--------|
| Exactitude scientifique | | 25 | | | |
| Cohérence pédagogique | | 20 | | | |
| Continuité narrative | | 20 | | | |
| Correspondance narration/animation | | 15 | | | |
| Continuité visuelle | | 10 | | | |
| Rythme audiovisuel | | 10 | | | |
| **Total** | | **100** | | | |

> Le score n'est **jamais** une preuve automatique de qualité. Le reviewer doit saisir la part qualitative avec justification + références de scènes.

## Vérifications déterministes (part code - scripts/quality_score.py)

| Vérification | Checked | Passed | Failed | Détails |
|--------------|---------|--------|--------|---------|
| Traçabilité des faits (factsUsed ⊂ lesson.facts) | | | | |
| Traçabilité des termes (onScreenText ⊂ keyTerms) | | | | |
| Validité du DAG (acyclicité, ordre topologique) | | | | |
| Miroir des transitions (in(Sn) = out(Sn-1)) | | | | |
| Cohérence durée/mots (écart ≤ 20 %) | | | | |
| Cohérence V-refs (présents dans bible) | | | | |
| Couverture des objectifs | | | | |

---

> بعد التنفيذ عبر الوكلاء المختصين، أعد `/review`.
