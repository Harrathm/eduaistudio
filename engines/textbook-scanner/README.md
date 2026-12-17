# U11 — ماسح الكتب المدرسية (Textbook Scanner)

> **U11 من v3.9** — يحوّل الكتب المدرسية الممسوحة ضوئياً (PDF عربي أو فرنسي)
> إلى أصول مكتبة (U7، نوع reference-image) منظمة **حسب المستوى وحسب مادة
> التخصص**: `library/manuel/<level>/<subject>/<chapter-slug>/`.

## الفكرة المعمارية

المكتبة لا تحتضن مانييفستاً ناقصاً أبداً — لذلك تُبنى الفصول في **منطقة
تحضير** خارج المكتبة (`output/textbook-scan/<book>/chapters/`)، ولا يدخل
الفصل المكتبة إلا بعد اكتمال وصف كل صورة (fr + ar + نوع)، حيث يولّد
`finalize --install` مانييفست asset.json وباني اللوحات build.py ويشغل
حراس المكتبة آلياً.

```
كتاب ممسوح (PDF)
   │  scan.py render  (PyMuPDF أو pdftoppm أو صور يدوية pNNN.jpg)
   ▼
output/textbook-scan/<book>/pages/p001.jpg …
   │  scan.py chapter  (نطاق صفحات الفصل من الفهرس + المستوى + المادة)
   ▼
chapters/<slug>/images.json  (هيكل: كل صفحة عنصر بوصف فارغ)
   │  scan.py crop    (اقتصاص الأشكال من الصفحات — صناديق بالنسب المئوية)
   │  scan.py annotate (النوع + وصف fr/ar — يقوم بها الوكيل عبر /scan-textbook)
   ▼
scan.py finalize --install   (بوابة: لا وصف ناقص، لا صفحة كاملة بلا قرار)
   │
   ▼
library/manuel/<level>/<subject>/<slug>/{asset.json, build.py, images.json, images/}
   → library.py validate + index تلقائياً → بوابة scientific-reviewer → validated
```

## الاستعمال

```bash
# 1) رندر صفحات الكتاب (اختر دقة 150 DPI للمسح العادي، 300 للطباعة الدقيقة)
python engines/textbook-scanner/scan.py render chemin/vers/manuel.pdf \
    --book svt-4scs-2010 --pages 1-400 --dpi 150 --lang fr

# 2) فصل من فهرس الكتاب
python engines/textbook-scanner/scan.py chapter output/textbook-scan/svt-4scs-2010 \
    --slug t1-c1-fonction-reproductrice-homme --pages 6-25 \
    --title-fr "La fonction reproductrice chez l'homme" \
    --title-ar "الوظيفة التناسلية عند الرجل" \
    --level 4eme-sciences-experimentales --subject svt --lang fr

# 3) اقتصاص شكل من صفحة (صندوق بالنسب المئوية x0,y0,x1,y1)
python engines/textbook-scanner/scan.py crop output/textbook-scan/svt-4scs-2010 \
    --chapter t1-c1-fonction-reproductrice-homme \
    --page 11 --box 8,20,92,75 --id p011-0049-micrographie --type micrographie

# 4) وصف صورة (يومئ عليها الوكيل البصري داخل /scan-textbook)
python engines/textbook-scanner/scan.py annotate output/textbook-scan/svt-4scs-2010 \
    --chapter t1-c1-fonction-reproductrice-homme \
    --id p011-0049-micrographie --type micrographie \
    --desc-fr "Micrographie de coupe de tube séminifère" \
    --desc-ar "مجهرية مقطع أنبوب منوي"

# 5) فحص التقدم ثم التثبيت
python engines/textbook-scanner/scan.py status output/textbook-scan/svt-4scs-2010
python engines/textbook-scanner/scan.py finalize output/textbook-scan/svt-4scs-2010 \
    --chapter t1-c1-fonction-reproductrice-homme --install \
    --source-title "Manuel SVT 4ème Sc. Exp., CNP Tunisie 2010" \
    --source-url https://www.cnp.tn/
```

## اصطلاحات إلزامية

1. **`--level` مطابق حرفياً لحقل level في المانييفست** (مثال الكتاب
   التونسي: `4eme-sciences-experimentales`) — هو الذي يقسم شجرة المكتبة
   ويُستعمل في `python scripts/library.py list --level <قيمة>`.
2. **`--subject` مادة التخصص** (svt اليوم؛ مواد أخرى لاحقاً دون تغيير
   البنية — `--domain` في library.py).
3. **معرف الصورة**: `p<صفحة>-<رقم>-<نوع>` (مثل `p011-0049-micrographie`)
   — نفس اصطلاح بنك v2.8.
4. **الأنواع المقبولة**: schema / photo / micrographie / graphique /
   tableau / objet — والصفحة الكاملة `page` ترفضها بوابة finalize إلا
   بقرار صريح (`--allow-pages`) لأن الأصل النافع هو الشكل لا الصفحة.
5. **مصدر الكتاب واجب** عند التثبيت (`--source-title` + `--source-url`
   يبدأ بـ https://) — أصل بلا مصدر لا يخرج من draft (قاعدة U7).

## من يقوم بالوصف؟ (دور الموديل الموحّد)

الماسح آلي في كل شيء إلا الوصف — وهذا مقصود: `desc.fr/ar` يكتبها وكيل
`/scan-textbook` (الموديل الموحّد VL عبر opencode) قراءةً من صور الصفحات
نفسها، بمصطلحات الكتاب التونسي حرفياً، ثم تُراجع عينات منها على بوابة
scientific-reviewer. لا OCR خارجي ولا خدمة سحابية — كل شيء داخل الاستوديو.

## محركات الرندر بالأولوية

1. **PyMuPDF** (`pip install pymupdf`) — الأفضل، يرندر أي صفحة.
2. **pdftoppm** (poppler-utils) — موجود افتراضياً في أغلب الأنظمة.
3. **يدوي** — ضع صفحاتك بنفسك `pages/p001.jpg, p002.jpg…` ثم أكمل من
   `chapter` (يخبرك `render` بذلك إذا لم يجد محركاً).

## علاقة الوحدة U11 بـ U9 (بنك v2.8)

بنك `library/manuel/` الحالي (482 صورة، 15 فصلاً) هو سلف هذه الوحدة —
أُعيدت هيكلته في v3.9 إلى `library/manuel/4eme-sciences-experimentales/svt/`
(بلا أي تغيير في المحتوى أو المعرفات)، والسكانر يعمل على نفس المخطط
(asset.manifest) ونفس باني اللوحات (`plates.py`) فتتجانس كل أصول الكتب —
القديمة والجديدة — في الشجرة ذاتها.
