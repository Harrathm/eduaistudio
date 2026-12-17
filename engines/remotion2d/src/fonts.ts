/**
 * تحميل الخطوط المحلية (v3.0 — Charte 2026) من assets/fonts — بلا إنترنت.
 * الملفات تُزامن تلقائياً إلى public/assets عبر sync-assets.js قبل dev/render/still.
 *
 * عائلتا الثيم (eduai.theme.json v3.0 + eduai_learning.html):
 *   · Cormorant Garamond — العناوين اللاتينية (charte 2026, eduai_learning.html)
 *   · DM Sans — المتون والواجهات اللاتينية (charte 2026, eduai_learning.html)
 * وتُحمَّل معهما Tajawal للتغطية العربية — سلسلة الاحتياط في theme.ts تُسقط المحرف العربي تلقائياً عليها.
 *
 * ⚠️ À ajouter : les fichiers TTF de Cormorant Garamond et DM Sans ne sont pas encore
 *   dans ce dépôt. Les télécharger depuis Google Fonts (OFL) puis les placer dans :
 *   assets/fonts/CormorantGaramond/ et assets/fonts/DMSans/ (voir fonts/README.md).
 *   En attendant, le try/catch passe en grâce sur la police système.
 *
 * الأمان: Any فشل في التحميل يُسجل تحذيراً ويكمل التصدير بخط النظام —
 * لا يعلّق الفيديو أبداً (continueRender يُستدعى دائماً).
 */
import { continueRender, delayRender, staticFile } from "remotion";

const waitForFonts = delayRender("تحميل خطوط charte 2026 المحلية");

const fontFace = (family: string, weight: string, file: string, style = "normal") =>
  new FontFace(family, `url(${staticFile(`assets/fonts/${file}`)})`, {
    weight,
    style,
    display: "block",
  }).load();

Promise.all([
  // ---- Charte 2026 : typographie latine (eduai_learning.html) ----
  // Cormorant Garamond — titres (Italique = signature «AI» de la marque)
  // Polices variables couvrant les poids 300–700
  fontFace("Cormorant Garamond", "300 700", "Cormorant_Garamond/CormorantGaramond-VariableFont_wght.ttf"),
  fontFace("Cormorant Garamond", "300 700", "Cormorant_Garamond/CormorantGaramond-Italic-VariableFont_wght.ttf", "italic"),
  // DM Sans — corps & interface (300–700)
  fontFace("DM Sans", "300 700", "DM_Sans/DMSans-VariableFont_opsz,wght.ttf"),
  fontFace("DM Sans", "300 700", "DM_Sans/DMSans-Italic-VariableFont_opsz,wght.ttf", "italic"),
  // ---- Profil alternatif Science Lab (config/eduai.theme.science-lab.json) ----
  // Lexend — display du profil (OFL, variable 100–900)
  fontFace("Lexend", "100 900", "Lexend/Lexend-VariableFont_wght.ttf"),
  // Atkinson Hyperlegible — labels, équations et corps du profil (OFL, statique 400/700)
  fontFace("Atkinson Hyperlegible", "400", "Atkinson_Hyperlegible/AtkinsonHyperlegible-Regular.ttf"),
  fontFace("Atkinson Hyperlegible", "700", "Atkinson_Hyperlegible/AtkinsonHyperlegible-Bold.ttf"),
  // Noto Sans — repli du profil (grec μ/Δ, cyrillique, dévanagari)
  fontFace("Noto Sans", "100 900", "Noto_Sans/NotoSans-VariableFont_wght.ttf"),
  // ---- Couverture arabe (leçons ar — repli automatique) ----
  // خط Cairo المتغير يغطي كل الأوزان (بما فيها 700 و800)
  fontFace("Cairo", "200 900", "Cairo/Cairo-VariableFont_wght.ttf"),
  fontFace("Tajawal", "400", "Tajawal/Tajawal-Regular.ttf"),
  fontFace("Tajawal", "500", "Tajawal/Tajawal-Medium.ttf"),
  fontFace("Tajawal", "700", "Tajawal/Tajawal-Bold.ttf"),
])
  .then((loaded) => {
    loaded.forEach((f) => document.fonts.add(f));
  })
  .catch((err) => {
    // لا نوقف التصدير أبداً بسبب خطأ خطوط — نسجل ونكمل بالبديل
    console.warn(
      "[eduai-fonts] تعذر تحميل خط محلي — جرّب npm run assets:sync ثم أعد المحاولة.",
      err
    );
  })
  .finally(() => continueRender(waitForFonts));
