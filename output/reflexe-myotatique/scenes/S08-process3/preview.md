# S08 — Intégration nerveuse et inhibition réciproque

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | remotion (Remotion 2D) |
| الفصل | Le centre : la moelle épinière (C3) |
| لغة الدرس | fr — الاتجاه LTR |
| المدة | 45.0 ث (1350 إطاراً @30fps) |
| الانتقال | fade داخل / fade خارج |
| التركيبة | `S08_process` |
| الحقائق | F03 (تثبيط متبادل عبر العصبونات البينية) |

## ما يعرضه المشهد

مخطط تكامل عصبي: سلسلة استثارية أفقية (مغزل ← عصبون حسي Ia ← عصبون محرك ←
عضلة) ترسم بأسهم خضراء من اليمين إلى اليسار، ثم فرع **تثبيطي** أحمر متقطع
(عصبون بيني ← عضلة مضادة) يجسّد **التثبيط المتبادل**، مع تصحيح فكرة «المنعكس
يصعد إلى الدماغ» و`FormulaCard` تلخّص الإدماج.

## التسلسل الزمني

| الإطار | الحدث |
|---|---|
| 4 | عنوان `Pas par le cerveau : trajet spinal direct` |
| 100–280 | ظهور صناديق السلسلة الاستثارية بتتابع (spring) |
| 300 / 380 / 460 | رسم الأسهم الاستثارية الخضراء |
| 560 | `CalloutBadge` danger: « Le cerveau n'est pas dans cette boucle » |
| 760–800 | العصبون البيني والعضلة المضادة |
| 830 | سهم أحمر **متقطع**: « Inhibition réciproque » |
| 980 | `FormulaCard`: `Excitation + Inhibition → réponse adaptée` |
| 1180 | `CalloutBadge` success: « Réflexe rapide et stéréotypé » |
| 1306 | fade out |

## النص على الشاشة

- العنوان: `Pas par le cerveau : trajet spinal direct` — الفرعي: `La moelle intègre excitation et inhibition`
- صناديق: `Fuseau / récepteur` — `Neurone Ia / voie sensitive` — `Motoneurone / corne ventrale` — `Muscle / se contracte`
- الفرع التثبيطي: `Interneurone / inhibiteur` — `Muscle antagoniste / se relâche`
- السهم: `Inhibition réciproque`
- `CalloutBadge`: `Le cerveau n'est pas dans cette boucle` / `Réflexe rapide et stéréotypé`
- الصيغة: `Excitation + Inhibition → réponse adaptée` — التعليق: `Intégration nerveuse au niveau spinal`

## نقاط المراجعة العلمية

1. الترتيب التشريحي صحيح: المغزل داخل العضلة ← عصبون حسي Ia ← (مشبك في القرن
   الظهري) ← عصبون محرك في القرن البطني ← الوصلة العصبية العضلية ← العضلة.
2. التثبيط المتبادل: العضلة المضادة **تُثبَّط وتسترخي** عندما تتقلص العضلة
   المستثارة (F03) — التمييز البصري: أحمر + خط متقطع + كلمة `inhibiteur`.
3. لا يُقال إن المنعكس يمرّ بالدماغ؛ الشارة الحمراء تنفي ذلك صراحةً.
4. لا أرقام مخترعة (لا زمن كمون، لا ترددات).

## المراجعة البصرية

- [ ] مسار السلسلة يقرأ من اليسار إلى اليمين (LTR)، والأسهم كلها نحو اليمين.
- [ ] السهم التثبيطي متمايز بوضوح (سمك أقل + تعرّج متقطع + لون danger).
- [ ] لا تراكب بين `FormulaCard` والرقاقة الخضراء.
- [ ] كل الأيقونات (target / waves / zap / heart-pulse / activity / brain) ظاهرة.
- [ ] كل عنصر نصي ≤ 12 كلمة.
