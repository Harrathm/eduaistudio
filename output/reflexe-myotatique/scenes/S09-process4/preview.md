# S09 — Vitesse de conduction et contrôle du trajet

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | remotion (Remotion 2D) |
| الفصل | Vitesse de conduction et tracé du message (C4) |
| لغة الدرس | fr — الاتجاه LTR |
| المدة | 37.0 ث (1110 إطاراً @30fps) |
| الانتقال | fade داخل / fade خارج |
| التركيبة | `S09_process` |
| الحقائق | F01 (أحادي المشبك) — F02 (إصابة المسار تُبطل المنعكس) |

## ما يعرضه المشهد

`LineChart` يرسم **تخطيطاً نوعياً** للاستجابة المستثارة (potentiel évoqué):
خط أساس ← ذروة ← عودة، بخط عتبة « Niveau attendu ». إلى جانبه `CounterStat`
يعدّ **1 synapse** (أحادي المشبك)، و`LowerThird` يشرح الاستعمال السريري،
ورقاقة تحذير: انخفاض الاستجابة أو غيابها يدلّ على إصابة في المسار (F02).

## تنبيه علمي مهم (المراجع يقرأه أولاً)

`lesson.json` **لا يحوي أي قيمة عددية** لسرعة التوصيل (m/s). لذلك:

- **لم تُعرض أي قيمة سرعة مخترعة**. المحور العمودي **نوعي ترتيبي** فقط:
  `0 = absent / 3 = présent`، مكتوب صراحةً في تعليق أسفل المنحنى.
- `CounterStat` لا يقيس السرعة بل يعدّ **عدد المشابك في القوس = 1** (F01)،
  وهو رقم بنيوي مأخوذ من الدرس لا قياس تجريبي.
- خط العتبة `Niveau attendu` دلالي (مستوى متوقّع على نفس السلّم النوعي)، لا
  عتبة فيزيولوجية بوحدة m/s.

## التسلسل الزمني

| الإطار | الحدث |
|---|---|
| 4 | عنوان `Vitesse de conduction : mètres par seconde` + فرعي |
| 120 | بدء رسم `LineChart` (بطيء، ~3 ث) |
| 300 | `CounterStat` يعدّ إلى 1 — `synapse unique` |
| 430 | `CalloutBadge` info: `Réflexe monosynaptique` |
| 600 | `LowerThird`: `Potentiels évoqués — contrôle clinique du trajet` |
| 700 | `CalloutBadge` warning: `Une baisse signale une lésion du trajet` |
| 1066 | fade out |

## النص على الشاشة

- العنوان: `Vitesse de conduction : mètres par seconde`
- الفرعي: `Les potentiels évoqués contrôlent l'intégrité du trajet`
- محور الزمن (يسار ← يمين): `Repos` — `Stimulus` — `Pic` — `Retour`
- تعليق المنحنى: `Tracé qualitatif — aucune valeur chiffrée (0 = absent, 3 = présent)`
- الشريط السفلي: `Vitesse de conduction` / `Potentiels évoqués — contrôle clinique du trajet`

## نقاط المراجعة العلمية

1. الرسالة الفيزيولوجية: قياس التوصيل يشهد على **سلامة المسار**؛ تباطؤ/غياب
   الاستجابة = إصابة (F02: إصابة النخاع السفلى أو قطع العصب الوركي يبطل
   المنعكس).
2. لا تُنسب قيمة رقمية للسرعة في أي عنصر — تأكيد صريح عبر التعليق.
3. ترتيب الزمن على المحور من اليسار إلى اليمين (LTR). `LineChart` يرسم النقطة
   الأولى يميناً، لذا مُرّرت النقاط **بترتيب معكوس**؛ تحقّق المراجع أن
   `Repos` في أقصى اليسار و`Retour` في أقصى اليمين.
4. `1 synapse` صحيح: المنعكس الدوراني أحادي المشبك (F01).

## المراجعة البصرية

- [ ] اتجاه محور الزمن يسار ← يمين مع تسميات مقروءة.
- [ ] `LowerThird` لا يحجب المحور السيني للمنحنى.
- [ ] `CounterStat` مقروء (خط hero) والوسم تحته واضح.
- [ ] تعليق « Tracé qualitatif » ظاهر ضمن الإطار.
- [ ] لا نص عربي.
