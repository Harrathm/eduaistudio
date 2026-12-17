#!/usr/bin/env node
/**
 * gen-components-doc.mjs — يولّد قسم «الفهرس الآلي» في docs/COMPONENTS.md
 * من src/library/library.json + سجل المشاهد — لا تحديث يدوي بعد اليوم.
 *
 *   npm run docs
 *
 * القسم يُكتب بين العلامتين AUTO-INDEX:START و AUTO-INDEX:END؛
 * إن لم توجدا يُلحق القسم بنهاية الملف.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const STUDIO = path.resolve(ROOT, "..", "..");
const DOC = path.join(STUDIO, "docs", "COMPONENTS.md");
const START = "<!-- AUTO-INDEX:START — يولد آلياً بـ npm run docs؛ لا تعدل يدوياً -->";
const END = "<!-- AUTO-INDEX:END -->";

const lib = JSON.parse(fs.readFileSync(path.join(ROOT, "src", "library", "library.json"), "utf8"));

const CATEGORY_AR = {
  titles: "عناوين",
  diagram: "مخططات وتسميات",
  comparison: "مقارنات",
  charts: "رسوم بيانية",
  sync: "تزامن صوتي",
  structure: "هيكل وخواتم",
  transitions: "انتقالات",
  media: "وسائط",
  motion: "Mouvement",
};

const rows = [];
let count = 0;
for (const [cat, def] of Object.entries(lib.categories)) {
  for (const comp of def.components) {
    count += 1;
    const isNew = comp.newIn ? ` **جديد v${comp.newIn}**` : "";
    rows.push(`| ${comp.id} | ${CATEGORY_AR[cat] ?? cat} | \`${comp.file}\` | ${comp.useCase}${isNew} |`);
  }
}

// المشاهد المسجلة (التركيبات)
const scenesCode = fs.readFileSync(path.join(ROOT, "src", "scenes", "index.ts"), "utf8");
const consts = new Map();
for (const m of scenesCode.matchAll(/import\s*\{([^}]+)\}\s*from\s*"\.\.\/compositions\/(\w+)"/g)) {
  const file = path.join(ROOT, "src", "compositions", `${m[2]}.tsx`);
  if (fs.existsSync(file)) {
    for (const c of fs.readFileSync(file, "utf8").matchAll(/export const (\w+)\s*=\s*(?:"([^"]*)"|(\d+))/g)) {
      consts.set(c[1], { value: c[2] ?? Number(c[3]), file: m[2] });
    }
  }
}
const compRows = [];
for (const m of scenesCode.matchAll(/id:\s*(\w+)[\s\S]{0,500}?description:\s*"([^"]+)"/g)) {
  const id = consts.get(m[1]);
  if (id) compRows.push(`| \`${id.value}\` | ${m[2].replace(/\s+/g, " ")} |`);
}

const section = `${START}
_آخر توليد: ${new Date().toISOString().slice(0, 10)} — إصدار الفهرس ${lib.version} (${count} مكوّناً)_

## المكوّنات حسب الفئة

| المكوّن | الفئة | الملف | الاستعمال |
|---|---|---|---|
${rows.join("\n")}

## المشاهد المسجلة في جذر Remotion

| المعرّف | الوصف |
|---|---|
${compRows.join("\n")}
${END}`;

let doc = fs.readFileSync(DOC, "utf8");
if (doc.includes(START)) {
  const re = new RegExp(`${START.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}[\\s\\S]*?${END.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`);
  doc = doc.replace(re, section);
} else {
  doc = `${doc.trimEnd()}\n\n---\n\n# الفهرس الآلي\n\n${section}\n`;
}
fs.writeFileSync(DOC, doc);
console.log(`[gen-components-doc] حُدّث الفهرس الآلي: ${count} مكوّناً، ${compRows.length} مشهداً -> docs/COMPONENTS.md`);
