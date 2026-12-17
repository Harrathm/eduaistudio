#!/usr/bin/env node
/**
 * eduai-verify.mjs — بوابة جودة محرك الموشن ثنائي الأبعاد (Unit 2).
 *
 * فحوص آلية بلا أي اعتماديات خارجية (Node خالص) تطبّق قواعد AGENTS.md
 * وlibrary.json على مستوى الكود — تُشغل عبر:
 *
 *   npm run verify   (هذا الفحص + typecheck)
 *   npm run lint     (هذا الفحص فقط)
 *
 * القواعد الثماني:
 *   R1 مسارات الضبط      — استيرادات theme.ts وtsconfig تصل فعلاً إلى ملفات موجودة
 *                          (اختبار انحدار لعطل v2.8: ../../config/ كان يشير لمجلد غير موجود)
 *   R2 الألوان           — لا hex خام؛ ولا rgba يطابق لون علامة/حالة/نطاق (استعمل alpha())
 *   R3 التوثيق           — كل مكوّن له كتلة TSDoc واسم مكوّن PascalCase
 *   R4 تكافؤ الفهرس      — library.json يطابق ملفات src/components/ في الاتجاهين
 *   R5 حد الكلمات        — لا نص يتجاوز quality.maxWordsPerTextElement (12) كلمة
 *   R6 سجل المشاهد       — استيرادات scenes/index.ts موجودة، والمعرفات فريدة والمدد موجبة
 *   R7 عقد الضبط         — config/eduai.theme.json وvideo.properties.json يحملان المفاتيح الملزمة
 *   R8 الخطوط والأيقونات — ملفات الخطوط المشار إليها موجودة، وكل اسم أيقونة له ملف svg
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const STUDIO = path.resolve(ROOT, "..", "..");
const SRC = path.join(ROOT, "src");
const rel = (p) => path.relative(STUDIO, p).split(path.sep).join("/");

const read = (p) => fs.readFileSync(p, "utf8");
const exists = (p) => fs.existsSync(p);
const listTsx = (dir) =>
  fs.readdirSync(dir).filter((f) => f.endsWith(".tsx")).map((f) => path.join(dir, f));

const results = [];
const rule = (id, name, fn) => {
  const errors = [];
  const warnings = [];
  const ctx = {
    error: (msg) => errors.push(msg),
    warn: (msg) => warnings.push(msg),
  };
  try {
    fn(ctx);
  } catch (e) {
    errors.push(`تعذر تنفيذ القاعدة: ${e.message}`);
  }
  results.push({ id, name, errors, warnings });
};

/* ---------- أدوات مشتركة ---------- */

/** يزيل التعليقات كتلوكية وسطرية حتى لا تُحسب النصوص داخلها */
const stripComments = (code) =>
  code
    .replace(/\/\*[\s\S]*?\*\//g, (m) => m.replace(/[^\n]/g, ""))
    .replace(/(^|[^:])\/\/[^\n]*/g, "$1");

/** ألوان الثيم كـ "r,g,b" لكشف rgba المطابق لها */
const themeRgbKeys = (obj, out) => {
  for (const v of Object.values(obj ?? {})) {
    if (typeof v === "string" && /^#[0-9a-fA-F]{6}$/.test(v)) {
      const r = parseInt(v.slice(1, 3), 16);
      const g = parseInt(v.slice(3, 5), 16);
      const b = parseInt(v.slice(5, 7), 16);
      out.add(`${r},${g},${b}`);
    } else if (v && typeof v === "object") {
      themeRgbKeys(v, out);
    }
  }
  return out;
};

/* ---------- R1: مسارات الضبط ---------- */
rule("R1", "مسارات الضبط", (ctx) => {
  const themePath = path.join(SRC, "theme.ts");
  if (!exists(themePath)) return ctx.error("src/theme.ts غير موجود");
  const imports = [...read(themePath).matchAll(/from\s+"([^"]+\.json)"/g)].map((m) => m[1]);
  if (imports.length === 0) ctx.error("theme.ts لا يستورد أي ملف ضبط json");
  for (const imp of imports) {
    const resolved = path.resolve(path.dirname(themePath), imp);
    if (!exists(resolved)) {
      ctx.error(
        `theme.ts يستورد "${imp}" لكنه لا يوجد (${rel(resolved)}) — عطل v2.8: ../../config/ كان يشير إلى engines/config/ غير الموجود؛ الصحيح ../../../config/`
      );
    }
  }
  const tsconfig = JSON.parse(read(path.join(ROOT, "tsconfig.json")));
  for (const inc of tsconfig.include ?? []) {
    if (inc.includes("*")) continue;
    const resolved = path.resolve(ROOT, inc);
    if (!exists(resolved)) ctx.error(`tsconfig.json يدرج "${inc}" وهو غير موجود (${rel(resolved)})`);
  }
});

/* ---------- R2: الألوان ---------- */
rule("R2", "الألوان", (ctx) => {
  const themeJson = JSON.parse(read(path.join(STUDIO, "config", "eduai.theme.json")));
  const rgbSet = themeRgbKeys(themeJson.colors, new Set());
  const files = [...listTsx(path.join(SRC, "components")), ...listTsx(path.join(SRC, "compositions"))];
  for (const file of files) {
    const code = stripComments(read(file));
    const lines = code.split("\n");
    lines.forEach((line, i) => {
      for (const m of line.matchAll(/#([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b/g)) {
        ctx.error(`${rel(file)}:${i + 1} — لون خام "#${m[1]}" — الألوان من الثيم فقط (domainColor/stateColor/COLORS)`);
      }
      for (const m of line.matchAll(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)/g)) {
        const rgb = `${m[1]},${m[2]},${m[3]}`;
        if (rgbSet.has(rgb)) {
          ctx.error(`${rel(file)}:${i + 1} — rgba(${rgb},…) يطابق لوناً من الثيم — استورد alpha() من src/theme.ts بدل كتابته يدوياً`);
        }
      }
    });
  }
});

/* ---------- R3: التوثيق ---------- */
rule("R3", "التوثيق", (ctx) => {
  for (const file of listTsx(path.join(SRC, "components"))) {
    const code = read(file);
    if (!/\/\*\*/.test(code)) ctx.error(`${rel(file)} — بلا كتلة توثيق TSDoc`);
    if (!/export const [A-Z]\w+\s*:\s*React\.FC/.test(code)) {
      ctx.error(`${rel(file)} — لا يصدّر مكوّناً بصيغة export const Name: React.FC`);
    }
  }
});

/* ---------- R4: تكافؤ الفهرس ---------- */
rule("R4", "تكافؤ الفهرس", (ctx) => {
  const lib = JSON.parse(read(path.join(SRC, "library", "library.json")));
  const indexed = new Map();
  for (const [cat, def] of Object.entries(lib.categories)) {
    for (const comp of def.components) indexed.set(comp.id, { cat, file: comp.file });
  }
  for (const [id, meta] of indexed) {
    const p = path.join(ROOT, meta.file);
    if (!exists(p)) ctx.error(`library.json يفهرس ${id} لكن ${meta.file} غير موجود`);
  }
  const exported = new Map();
  for (const file of listTsx(path.join(SRC, "components"))) {
    for (const m of read(file).matchAll(/export const ([A-Z]\w+)\s*:\s*React\.FC/g)) {
      exported.set(m[1], rel(file));
    }
  }
  for (const name of exported.keys()) {
    if (!indexed.has(name)) {
      ctx.error(`${name} (${exported.get(name)}) موجود على القرص لكنه غير مفهرس في library.json — «أعد الاستخدام قبل الإنشاء» يبدأ من الفهرس`);
    }
  }
  for (const id of indexed.keys()) {
    if (!exported.has(id)) ctx.error(`${id} مفهرس في library.json لكن لا يُصدَّر من ${indexed.get(id).file}`);
  }
});

/* ---------- R5: حد الكلمات ---------- */
rule("R5", "حد الكلمات", (ctx) => {
  const props = JSON.parse(read(path.join(STUDIO, "config", "video.properties.json")));
  const maxWords = props.quality?.maxWordsPerTextElement ?? 12;
  const textProps = ["title", "subtitle", "text", "label", "question", "caption", "center", "vsLabel", "nextLesson", "cta", "term"];
  const re = new RegExp(`(?<![-\\w])(?:${textProps.join("|")})\\s*[:=]\\s*"([^"]*)"`, "g");
  const files = [...listTsx(path.join(SRC, "components")), ...listTsx(path.join(SRC, "compositions"))];
  for (const file of files) {
    const code = stripComments(read(file));
    const lines = code.split("\n");
    lines.forEach((line, i) => {
      for (const m of line.matchAll(re)) {
        const words = m[1].trim().split(/\s+/).filter(Boolean).length;
        if (words > maxWords) {
          ctx.error(`${rel(file)}:${i + 1} — نص ${words} كلمة (الحد ${maxWords}): "${m[1].slice(0, 40)}…"`);
        }
      }
    });
  }
});

/* ---------- R6: سجل المشاهد ---------- */
rule("R6", "سجل المشاهد", (ctx) => {
  const regPath = path.join(SRC, "scenes", "index.ts");
  if (!exists(regPath)) return ctx.error("src/scenes/index.ts غير موجود");
  const code = stripComments(read(regPath)); // أمثلة الاستيراد في التعليقات لا تُحسب
  for (const m of code.matchAll(/from\s+"(\.[^"]+)"/g)) {
    const resolved = path.resolve(path.dirname(regPath), m[1]);
    if (!exists(resolved) && !exists(resolved + ".tsx") && !exists(resolved + ".ts")) {
      ctx.error(`scenes/index.ts يستورد "${m[1]}" وهو غير موجود`);
    }
  }
  // جمع قيم المدد والمعرفات من ملفات التركيبات
  const consts = new Map(); // الاسم -> قيمة عددية إن كانت حرفية
  const defined = new Set(); // كل اسم مُصدّر (حتى المحسوب برمجياً)
  for (const file of listTsx(path.join(SRC, "compositions"))) {
    for (const m of read(file).matchAll(/export const (\w+)\s*=\s*(?:"([^"]*)"|(\d+))?/g)) {
      defined.add(m[1]);
      if (m[2] !== undefined || m[3] !== undefined) consts.set(m[1], m[2] ?? Number(m[3]));
    }
  }
  const ids = new Set();
  for (const m of code.matchAll(/id:\s*(\w+)/g)) {
    if (!defined.has(m[1])) {
      ctx.error(`scenes/index.ts: المعرّف ${m[1]} غير معرّف في ملفات التركيبات`);
      continue;
    }
    const val = consts.get(m[1]);
    if (typeof val === "string") {
      if (ids.has(val)) ctx.error(`معرّف مكرر في السجل: ${val}`);
      ids.add(val);
    } else {
      ids.add(m[1]); // محسوب — تكفي الإشارة إلى تعريفه
    }
  }
  if (ids.size === 0) ctx.error("السجل المركزي فارغ — لا مشهد مسجل");
  for (const m of code.matchAll(/durationInFrames:\s*(\w+)/g)) {
    if (!defined.has(m[1])) {
      ctx.error(`scenes/index.ts: المدة ${m[1]} غير معرّفة`);
      continue;
    }
    const val = consts.get(m[1]);
    if (val !== undefined && (typeof val !== "number" || val <= 0)) {
      ctx.error(`scenes/index.ts: المدة ${m[1]}=${val} غير موجبة`);
    }
  }
});

/* ---------- R7: عقد الضبط ---------- */
rule("R7", "عقد الضبط", (ctx) => {
  const theme = JSON.parse(read(path.join(STUDIO, "config", "eduai.theme.json")));
  const need = (obj, keyPath) => {
    const parts = keyPath.split(".");
    let cur = obj;
    for (const p of parts) {
      if (cur === undefined || cur === null || !(p in cur)) {
        ctx.error(`eduai.theme.json ينقصه المفتاح ${keyPath}`);
        return;
      }
      cur = cur[p];
    }
  };
  [
    "colors.bg.deep", "colors.brand.primary", "colors.brand.secondary",
    "colors.state.info", "colors.state.success", "colors.state.warning", "colors.state.danger",
    "colors.text.primary", "colors.text.onBrand", "colors.domain.biology", "colors.domain.anatomy",
    "colors.domain.hormone", "colors.domain.genetics", "colors.panel.fill", "colors.panel.border",
    "typography.heading.family", "typography.body.family", "typography.sizes.title",
    "motion.durationsFrames.medium", "motion.staggerFrames", "motion.spring.damping",
  ].forEach((k) => need(theme, k));

  const vp = JSON.parse(read(path.join(STUDIO, "config", "video.properties.json")));
  if (!(vp.video?.fps > 0)) ctx.error("video.properties.json: video.fps مفقود أو غير موجب");
  if (!(vp.video?.resolution?.width > 0) || !(vp.video?.resolution?.height > 0)) {
    ctx.error("video.properties.json: video.resolution مفقود");
  }
  for (const lang of ["ar", "fr", "en"]) {
    if (!(vp.language?.presets?.[lang]?.wpm > 0)) {
      ctx.error(`video.properties.json: language.presets.${lang}.wpm مفقود`);
    }
  }
  if (!(vp.quality?.maxWordsPerTextElement > 0)) {
    ctx.error("video.properties.json: quality.maxWordsPerTextElement مفقود");
  }

  // الخطوط المحملة في fonts.ts تغطي عائلتي الثيم (الاستدعاء عبر الدالة المساعدة fontFace)
  const fontsCode = read(path.join(SRC, "fonts.ts"));
  const loaded = new Set(
    [...fontsCode.matchAll(/(?:new FontFace|fontFace)\("([^"]+)"/g)].map((m) => m[1])
  );
  for (const fam of [theme.typography.heading.family, theme.typography.body.family]) {
    if (!loaded.has(fam)) ctx.error(`fonts.ts لا يحمّل خط "${fam}" المطلوب في الثيم`);
  }
});

/* ---------- R8: الخطوط والأيقونات ---------- */
rule("R8", "الخطوط والأيقونات", (ctx) => {
  // ملفات الخطوط — تُذكر كنصوص حرفية بصيغة "Cairo/xxx.ttf" داخل fontFace(...)
  const fontsCode = read(path.join(SRC, "fonts.ts"));
  for (const m of fontsCode.matchAll(/"([A-Za-z][\w-]*\/[\w.-]+\.ttf)"/g)) {
    const p = path.join(STUDIO, "assets", "fonts", m[1]);
    if (!exists(p)) ctx.error(`fonts.ts يشير إلى ${m[1]} وهو غير موجود في assets/fonts/`);
  }
  // أسماء الأيقونات المستعملة في الكود
  const iconRe = /(?:name|icon|centerIcon)\s*[:=]\s*"([a-z][a-z0-9-]*)"/g;
  const files = [...listTsx(path.join(SRC, "components")), ...listTsx(path.join(SRC, "compositions"))];
  for (const file of files) {
    const code = stripComments(read(file));
    for (const m of code.matchAll(iconRe)) {
      const svg = path.join(STUDIO, "assets", "icons", `${m[1]}.svg`);
      if (!exists(svg)) {
        ctx.error(`${rel(file)} — أيقونة "${m[1]}" بلا ملف svg في assets/icons/ (راجع ICONS.md)`);
      }
    }
  }
});

/* ---------- التقرير ---------- */
let fails = 0;
console.log("\nEDUAI Motion Studio — بوابة جودة محرك الموشن (Unit 2)");
console.log("=".repeat(64));
for (const r of results) {
  const ok = r.errors.length === 0;
  if (!ok) fails += r.errors.length;
  const mark = ok ? "PASS" : "FAIL";
  console.log(`[${mark}] ${r.id} ${r.name}${ok ? "" : ` — ${r.errors.length} مخالفة`}`);
  for (const e of r.errors) console.log(`        ${e}`);
  for (const w of r.warnings) console.log(`        (تنبيه) ${w}`);
}
console.log("=".repeat(64));
const total = results.reduce((n, r) => n + r.errors.length, 0);
if (fails === 0) {
  console.log(`النتيجة: ${results.length}/${results.length} قواعد سليمة — البوابة مفتوحة`);
  process.exit(0);
} else {
  console.log(`النتيجة: ${total} مخالفة — أصلحها قبل أي بناء أو تصدير`);
  process.exit(1);
}
