# سجل التحسين العميق — DEEP-BACKLOG

> **مصدر الحقيقة لدورات `/deep-improve`.** يديره الوكيل العميق (deep-agent)
> حصراً: كل بند يُضاف من تقرير تدقيق فعلي (`scripts/deep_audit.py`)، وكل
> بند يُنجز يوثّق قياسه قبل/بعد. لا يُحرَّر يدوياً.

## دورة حياة البند

```
مرشّح (من تقرير تدقيق) → مفتوح (اخاره المستخدم) → قيد التنفيذ
        → منجز (حارس أخضر + قياس قبل/بعد) → مؤرشف في أسفل الملف
        └→ فاشل (كسر حارساً): يُسجّل سبب التراجع ثم يُغلق بقرار المستخدم
```

## البنود المفتوحة

| المعرف | الخطورة | المحور | البند | الدليل (من آخر تدقيق) | الحالة |
|---|---|---|---|---|---|

## الأرشيف (البنود المنجزة)

| D-001 | منخفض | remotion | تفعيل بوابة eduai-verify | قبل: node_modules غائب/ب Skip → بعد: موجود تعمل | الحراس: PASS · الملفات: لا تعديل كود (متجاوز بمستجد tsc) |
| D-002 | عالي | guards | [قرار المستخدم 2026-12-13] حذف output/use microscope + توسيع schema computer_science | قبل: validate 108 ملف/37 فشل/1 تحذير → بعد: 76 ملف/0 فشل/1 تحذير | الحراس: PASS · الملفات: محذوف output/use microscope (32 ملف JSON); معدل schemas/lesson.schema.json (enum subject + domain); معدل scripts/curriculum.py (خريطة domain); [تعديلات خارج نطاق الدورة المصرح به، بصمة 15:22–15:25، فاعل غير deep-agent] مكونات remotion CounterStat.tsx / LowerThird.tsx / QuizCard.tsx / EndCard.tsx + library/library.json + docs/COMPONENTS.md |
| D-004 | متوسط | remotion | توثيق وحل 8 أخطاء tsc (props) في مشاهد ML/S27 | قبل: 8 أخطاء TS2322 (groupThousands, side, dir, explanation)، tsc exit 2 → بعد: tsc نظيف، npm run verify exit 0 | الحراس: PASS · تنبيه: حسم هذا البند حدث خارج نطاق دورة D-002 المصرح به (المكونات الأربعة عدلت ببصمة 15:22–15:25، فاعل غير deep-agent) واكتُشف عند التحقق اللاحق للمدير |
| D-003 | متوسط | tooling | تصحيح خطأ عدّ deep_audit.py:67 | قبل: 68 معلناً (كل سطور تبدأ بـ FAIL) → بعد: 31 ملفاً حقيقياً على المخرجات المحفوظة (validate-all.txt: 68 قديم = 31 ملف + 37 تفاصيل FAIL:) + تقرير حي validate_all PASS | الحراس: PASS · الملفات: scripts/deep_audit.py (السطر 67 فقط) + docs/DEEP-BACKLOG.md |
| D-005 | منخفض | tooling | تصحيح deep_audit.py: check_remotion_gate يشغّل `npm run verify` من engines/remotion2d عبر معامل cwd جديد في run() مع حلّ npm.cmd عبر shutil.which على Windows، واستبدال الاقتراح الصلد "القواعد الفاشلة الثماني" باقتراح محايد يُبنى من أدلة سطور [FAIL]/error TS الحقيقية (حتى 3 أسطر) | قبل: تقرير حي eduai-verify FAIL رغم `npm run verify` المباشر exit 0 (8/8 + tsc نظيف) — ملاحظة عالية خطورة كاذبة (report-20261213-1533.md:13,45) → بعد: تقرير حي eduai-verify PASS بدون ملاحظة remotion (report-20261213-1538.md) + إثبات الفشل بنص اصطناعي عبر منطق الاستخراج الجديد، والمقترح بلا أي رقم | الحراس: PASS (validate 76/0/1 exit 0 · brand 110 · library 59/59 · verify exit 0) · الملفات: scripts/deep_audit.py (check_remotion_gate) + هذا السجل |

<!-- قاعدة التوثيق لكل بند منجز:
| D-xxx | الخطورة | المحور | البند | قبل: <رقم/حالة> → بعد: <رقم/حالة> · الحراس: PASS · الملفات: <قائمة> |
-->
