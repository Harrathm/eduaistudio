# S01 — Générique et titre du cours

| البند | القيمة |
|---|---|
| المشهد | S01 · intro |
| المحرك | Remotion (`appareil-reproducteur-homme-s01-intro`) |
| المدة | 9,5 ث = **285 إطاراً** (30 fps) |
| اللغة والاتجاه | **fr / LTR** — نص يساراً، الأسهم نحو اليمين |
| الانتقالات | `fade` دخولاً (8 إطارات) و`fade` خروجاً (8 إطارات) |
| الملفات | كود: `engines/remotion2d/src/scenes/appareil-reproducteur-homme/S01_intro.tsx` · معاينة: `preview.mp4` (0-90) · لقطة: `preview-still-150.png` |

## ماذا يعرض المشهد

لوحة جينيريك واحدة، بلا قطع داخلي، على Navy 100 مسطّح:

| الإطارات | الحركة |
|---|---|
| 0 → 8 | `TransitionStack` fade: غطاء كحلي يرتفع عند الفتح |
| 0 → 28 | trame `HexLattice` بشفافية 8٪ (سقف الشارة 15٪): ظهور 8 إطارات ثم **اختفاء في 18 إطاراً** حتى الإطار 28 |
| 2 → 10 | logotype **EDUAI Learning** الرسمي (`assets/brand/logo-white.png`، PNG القناة) يظهر بفوند 8 إطارات أعلى اليسار — لم يُعَد تركيبه برمجياً |
| 12 → 26 | **filet Orange 100 سماكة 3 px** يُرسم من اليسار إلى اليمين تحت اللوجو |
| 26 → 36 | العنوان Playfair 72 **crème**، محاذاة يسار: «Structure de l'appareil reproducteur de l'homme» — يصعد 24 px في 10 إطارات، ease-out-expo، بلا ارتداد، بلا خط سفلي |
| 34 → 42 | puce niveau أسفل يمين: أيقونة `graduation-cap` برتقالية + Inter 30 crème «4e année secondaire — Sciences expérimentales» داخل لوحة معتمة بحدّ كحلي |
| 42 → 277 | **ثبات تام** — لا نبض، لا تكبير، لا عنصر متحرك |
| 277 → 285 | fondu خروج 8 إطارات |

الجينيريك كامل في **42 إطاراً** (السقف 72، حدّ الشارة 90). لا هالة، لا ظل، لا تدرّج،
لا شفافية لوحة، لا بنفسجي — كل الألوان/الخطوط/المدد من `theme.ts` و`config/`.

## ما يجب أن يتحقق منه المراجع

- [ ] النص الحرفي: «Structure de l'appareil reproducteur de l'homme» — Playfair Display، crème، يساراً.
- [ ] الشريحة السفلية: «4e année secondaire — Sciences expérimentales» — Inter، بلا اختصار.
- [ ] اللوجو هو PNG القناة الرسمي (لا إعادة بناء)، فوقه لا ظل ولا نبض.
- [ ] الهوية: Navy 100 + Orange 100 فقط؛ لا ألوان خارج `config/eduai.theme.json`.
- [ ] التباين: crème/blanc على Navy ≥ 4.5:1 (فعلياً 17:1).
- [ ] الـ trame السداسية تُقرأ كخلفية خفيفة ثم تزول كاملاً (الإطار 28) فلا تنافس العنوان.
- [ ] لا نص يتجاوز 12 كلمة في عنصر واحد (العنوان 6 كلمات، الشريحة 6).
- [ ] خروج المشهد نظيف (إطار 285 كحلي كامل) ويدخل بسلاسة على S02 (hook).

## ملاحظات تقنية

- **compositionId**: `appareil-reproducteur-homme-s01-intro` — مولّد المشاهد U4 يُنتج
  `S01_intro` (شرطة سفلية) وهو مرفوض من Remotion ويسبب تصادماً بين الدروس؛ صُحّح
  في السجل `src/scenes/index.ts` (انظر تقرير العطل).
- **مكوّنات مستعملة**: `SceneShell` (slot `texture` جديد)، `AnimatedTitle`
  (`align="left"` + `easing="expo"` + `underline={false}` + `color`)، `HexLattice`
  (جديد، موثّق في `docs/COMPONENTS.md`)، `Icon` (`graduation-cap`)، `TransitionStack`
  (`duration` جديد).
- **assets**: `assets/brand/logo-white.png` + `assets/icons/graduation-cap.svg` (مُزامنان إلى `public/`).

## حالة الصوت

**sync-check pending — voice not yet generated** — لا وجود لـ `voice/voice.json`؛ لم تُزامَن
أي حركة مع النطق، والمشهد مبني على توقيت الستوري بورد فقط (wpm 150، 20 كلمة).
