import os from "node:os";
import { Config } from "@remotion/cli/config";

// إعدادات التصدير الموحدة لكل مشاهد الاستوديو
Config.setVideoImageFormat("jpeg");
Config.setCodec("h264");
Config.setOverwriteOutput(true);

// جودة إطارات JPEG الوسيطة — الافتراضي 80 يحزّز تدرجات البنفسجي التوهجة؛
// 90 يحافظ على نعومتها بكلفة زمنية طفيفة جداً.
Config.setJpegQuality(90);

// عامل الجودة/الحجم الرئيسي (نفس crf في config/video.properties.json)
Config.setCrf(18);

// التوازي: عدد نسخ المتصفح التي تتقاسم الإطارات أثناء التصدير.
// الافتراضي هنا: نصف الأنوية (بحد أقصى 8) — يوازن السرعة مع ذاكرة الجهاز.
// لتجاوزه عند التصديرات الطويلة أو الأجهزة القوية:
//   PowerShell:  $env:EDUAI_CONCURRENCY="12"; npm run render:demo
const envConcurrency = Number(process.env.EDUAI_CONCURRENCY);
Config.setConcurrency(
  Number.isFinite(envConcurrency) && envConcurrency >= 1
    ? Math.floor(envConcurrency)
    : Math.max(1, Math.min(8, Math.floor(os.cpus().length / 2)))
);

// ملاحظة: الأصول (أيقونات/خلفيات/شعارات/خطوط) تُزامن من assets/ إلى public/assets
// عبر sync-assets.js قبل كل أمر (pre-hooks في package.json) — لا تعدل public يدوياً.
