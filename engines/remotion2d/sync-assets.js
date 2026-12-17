#!/usr/bin/env node
/**
 * مزامنة أصول الاستوديو (أيقونات/خلفيات/شعارات/خطوط) من assets/ الجذر
 * إلى public/assets داخل مشروع Remotion — لأن staticFile() يقرأ من public فقط.
 * يجري تلقائياً قبل dev وrender (pre-hooks في package.json).
 *
 * v3.6 — مزامنة تزايدية: يقارن حجم + وقت التعديل (mtimeMs) لكل ملف
 * وينسخ المتغيّر حصراً، ويحذف ما لم يعد في المصدر — لا إعادة نسخ كاملة.
 */
const fs = require("fs");
const path = require("path");

const src = path.resolve(__dirname, "..", "..", "assets");
const dst = path.resolve(__dirname, "public", "assets");

if (!fs.existsSync(src)) {
  console.error("[sync-assets] المجلد المصدر غير موجود:", src);
  process.exit(1);
}

let copied = 0, removed = 0, kept = 0;

/** يجمع {مسار نسبي: mtimeMs+الحجم} لكل ملفات الشجرة */
function scan(root) {
  const map = new Map();
  const walk = (dir) => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(p);
      else {
        const st = fs.statSync(p);
        map.set(path.relative(root, p), `${st.mtimeMs}|${st.size}`);
      }
    }
  };
  if (fs.existsSync(root)) walk(root);
  return map;
}

const before = scan(dst);
const after = scan(src);

// حذف ما لم يعد في المصدر
for (const rel of before.keys()) {
  if (!after.has(rel)) {
    fs.rmSync(path.join(dst, rel), { force: true });
    removed += 1;
  }
}

// نسخ الجديد/المتغيّر حصراً
for (const [rel, sig] of after) {
  if (before.get(rel) !== sig) {
    const out = path.join(dst, rel);
    const from = path.join(src, rel);
    const st = fs.statSync(from);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.copyFileSync(from, out);
    // حافظ على mtime المصدر حتى تبقى المقارنة التزايدية صحيحة في المرات القادمة
    fs.utimesSync(out, st.atime, st.mtime);
    copied += 1;
  } else {
    kept += 1;
  }
}

// تنظيف المجلدات الفارغة المتبقية
const prune = (dir) => {
  if (!fs.existsSync(dir)) return;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.isDirectory()) prune(path.join(dir, entry.name));
  }
  if (dir !== dst && fs.readdirSync(dir).length === 0) fs.rmdirSync(dir);
};
prune(dst);

console.log(`[sync-assets] ${after.size} ملف في المصدر — نُسخ ${copied}، بقي ${kept}، حُذف ${removed}: ${src} -> ${dst}`);
