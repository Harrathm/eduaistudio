// مسبار تشخيصي: يقيس زمن إطلاق chrome-headless-shell (الذي يستعمله Remotion)
// مع مجموعات وسائط مختلفة لعزل الوسيطة التي تتسبب في تعليق البدء.
// الاستعمال (من مجلد engines/remotion2d):
//   node ../../output/library-showcase/diag/chrome-launch-probe.js <runs-per-variant>
const { spawn, spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const EXE = path.resolve(
  "node_modules/.remotion/chrome-headless-shell/158.0.8127.2-remotion-v3/win64/chrome-headless-shell-win64/chrome-headless-shell.exe",
);
const RUNS = Number(process.argv[2] || 2);
const LIMIT_MS = 20000;

// نفس ما يمرره Remotion في open-browser.js (الإصدار 4.0.240)
const REMOTION_ARGS = [
  "about:blank",
  "--allow-pre-commit-input",
  "--disable-background-networking",
  "--enable-features=NetworkService,NetworkServiceInProcess,CanvasDrawElement",
  "--disable-background-timer-throttling",
  "--disable-backgrounding-occluded-windows",
  "--disable-breakpad",
  "--disable-client-side-phishing-detection",
  "--disable-component-extensions-with-background-pages",
  "--disable-default-apps",
  "--disable-dev-shm-usage",
  "--no-proxy-server",
  "--proxy-server='direct://'",
  "--proxy-bypass-list=*",
  "--force-gpu-mem-available-mb=4096",
  "--disable-skia-graphite",
  "--disable-hang-monitor",
  "--disable-extensions",
  "--allow-chrome-scheme-url",
  "--disable-ipc-flooding-protection",
  "--disable-popup-blocking",
  "--disable-prompt-on-repost",
  "--disable-renderer-backgrounding",
  "--disable-sync",
  "--force-color-profile=srgb",
  "--metrics-recording-only",
  "--mute-audio",
  "--no-first-run",
  "--video-threads=2",
  "--enable-automation",
  "--password-store=basic",
  "--use-mock-keychain",
  "--enable-blink-features=IdleDetection",
  "--export-tagged-pdf",
  "--intensive-wake-up-throttling-policy=0",
  "--headless=old",
  "--no-sandbox",
  "--disable-setuid-sandbox",
  "--disable-background-media-suspend",
  "--allow-running-insecure-content",
  "--disable-component-update",
  "--disable-domain-reliability",
  "--disable-features=AudioServiceOutOfProcess,IsolateOrigins,site-per-process,Translate,BackForwardCache,AvoidUnnecessaryBeforeUnloadCheckSync,IntensiveWakeUpThrottling,LocalNetworkAccessChecks,BlockInsecurePrivateNetworkRequests,PrivateNetworkAccessSendPreflights,PrivateNetworkAccessRespectPreflightResults",
  "--disable-print-preview",
  "--disable-site-isolation-trials",
  "--disk-cache-size=268435456",
  "--hide-scrollbars",
  "--no-default-browser-check",
  "--no-pings",
  "--font-render-hinting=none",
  "--no-zygote",
  "--ignore-gpu-blocklist",
  "--enable-unsafe-webgpu",
  "--remotion-shared-memory-capture",
  "--remote-debugging-port=0",
];

const without = (args, ...flags) => args.filter((a) => !flags.includes(a));
const MINIMAL = ["about:blank", "--headless", "--no-sandbox", "--remote-debugging-port=0"];

const VARIANTS = {
  "A minimal +--disable-gpu": [...MINIMAL, "--disable-gpu"],
  "B minimal (no gpu flag)": MINIMAL,
  "C remotion-full": REMOTION_ARGS,
  "D remotion-full minus --no-zygote": without(REMOTION_ARGS, "--no-zygote"),
  "E minimal +--no-zygote": [...MINIMAL, "--no-zygote"],
  "F minimal +--disable-gpu +--no-zygote": [...MINIMAL, "--disable-gpu", "--no-zygote"],
};

const killTree = (pid) => {
  if (!pid) return;
  spawnSync("taskkill", ["/PID", String(pid), "/T", "/F"], { stdio: "ignore" });
};

const launchOnce = (args) =>
  new Promise((resolve) => {
    const t0 = Date.now();
    const udd = fs.mkdtempSync(path.join(os.tmpdir(), "eduai-launch-probe-"));
    const proc = spawn(EXE, [...args, `--user-data-dir=${udd}`], { stdio: ["ignore", "pipe", "pipe"] });
    let out = "";
    let settled = false;
    const finish = (result) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      killTree(proc.pid);
      resolve({ ...result, ms: Date.now() - t0, out: out.trim().replace(/\s+/g, " ").slice(0, 160) });
    };
    const onData = (d) => {
      out += d.toString("utf8");
      if (/DevTools listening on ws:\/\//.test(out)) finish({ ok: true });
    };
    proc.stdout.on("data", onData);
    proc.stderr.on("data", onData);
    proc.on("error", (e) => finish({ ok: false, error: String(e) }));
    proc.on("exit", (code, signal) => finish({ ok: false, code, signal }));
    const timer = setTimeout(() => finish({ ok: false, timeout: true }), LIMIT_MS);
  });

(async () => {
  if (!fs.existsSync(EXE)) {
    console.log("executable not found:", EXE);
    process.exit(2);
  }
  console.log(`browser: ${path.basename(EXE)} | limit ${LIMIT_MS} ms | ${RUNS} run(s) per variant\n`);
  const rows = [];
  for (const [name, args] of Object.entries(VARIANTS)) {
    for (let i = 1; i <= RUNS; i++) {
      const r = await launchOnce(args);
      rows.push({ variant: name, run: i, ...r });
      console.log(
        `${r.ok ? "OK  " : "HANG"}  ${String(r.ms).padStart(6)} ms  ${name}  (run ${i})` +
          (r.ok ? "" : `  -> ${r.timeout ? "no DevTools line within limit" : `exit ${r.code}`}${r.out ? " | " + r.out : ""}`),
      );
    }
  }
  const bad = [...new Set(rows.filter((r) => !r.ok).map((r) => r.variant))];
  console.log("\nvariants that hung:", bad.length ? bad.join(" ; ") : "none");
})();
