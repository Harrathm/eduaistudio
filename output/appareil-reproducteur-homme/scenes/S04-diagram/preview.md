# S04 — Vue interne du petit bassin

| الحقل | القيمة |
|---|---|
| النوع | diagram |
| المحرك | remotion |
| الفصل | Vue d'ensemble : organes internes et externes |
| لغة الدرس | fr |
| المدة | 30.5 ث (915 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 03 — عناصر التصميم: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire) |

## الوصف البصري
Coupe sagittale schématique du petit bassin en SVG, trait crème 4 px, remplissages navy clair. Repères neutres : vessie en avant, rectum en arrière. Les organes s'allument un à un avec étiquette à trait fin et ancre orange Ø 6 px : testicule droit et gauche dans le scrotum, épididyme en coiffe, canal déférent remontant, vésicule séminale derrière la vessie, prostate sous la vessie, canal éjaculateur au confluent, urètre descendant. Un trajet orange 100 se trace de la production vers la sortie, vers la droite puis vers le bas (LTR).

## التصميم (design v2 — اللوحة 03)
> عناصر: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire)

Lower third Navy 85 à filet orange, puis médaillon d'écosystème tunisien (oasis) ou document réel cadré ; le schéma principal s'annote par étiquettes à filet — chaque nouveau terme = une ancre Orange 100 + puce de vocabulaire. Le contexte s'ancre en Tunisie.

## ملاحظات الحركة
8 étiquettes en stagger 6 images, chaque leader line tracée en 8 images ; lower third au début ; coupes internes toutes les 4 s : bassin et repères (0 s) → testicules et épididyme (4 s) → canal déférent, vésicules, prostate (12 s) → trajet complet (20 s). Le trajet se trace en 20 images.

## النص على الشاشة
> Vue interne : testicules, épididymes, canaux déférents, vésicules séminales, prostate

المصطلحات الفرنسية: Testicule, Épididyme, Canal déférent, Vésicule séminale, Prostate, Canal éjaculateur, Urètre

## التعليق الصوتي
> Voici une coupe sagittale du petit bassin. La vessie, en avant, et le rectum, en arrière, servent de repères. Sous la vessie, deux testicules sont logés dans le scrotum. Chaque testicule est coiffé par l'épididyme, un conduit pelotonné. Le canal déférent monte ensuite vers le bassin. Derrière la vessie, les vésicules séminales rejoignent la prostate, placée sous la vessie. Leur confluence forme le canal éjaculateur. Repère le trajet : production, maturation, transport, sécrétions.

## العناصر
- مكوّنات: DiagramLabel, SmartArrow, LowerThird
- أيقونات: testis

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (previewCommand)
