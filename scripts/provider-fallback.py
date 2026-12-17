#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio — محرك التحويل الاحتياطي للمزود (Provider Fallback)
=========================================================================
عند تعطل المزود المدفوع (نفاد الرصيد 402، مفتاح مرفوض 401/403، تجاوز
الحد 429، انقطاع الخدمة 5xx/شبكة) يفحص هذا المحرك سلسلة المزودين
المجانيين بالأولوية، ثم يحوّل الاستوديو آلياً إلى أول خيار سليم — أو
يعرض قائمة بالخيارات العاملة ليختار المستخدم واحداً منها.

حد صادق يجب معرفته: OpenCode لا يتيح لسكريبت خارجي «اختطاف» موديل جلسة
قائمة أثناء تشغيلها. لذلك يعمل التحويل على مستوى الإعدادات الدائمة
(opencode.json + موديلات الوكلاء الأحد عشر) ويسري عند إعادة تشغيل
opencode أو جلسة جديدة — وفي الجلسة الحالية يمكن أيضاً التبديل يدوياً
بأمر OpenCode الأصلي /models.

الاستعمال من جذر المشروع (ويندوز: python بدل python3):
    python3 scripts/provider-fallback.py              قائمة تفاعلية: فحص + اختيار
    python3 scripts/provider-fallback.py check        فحص المزود النشط فقط
    python3 scripts/provider-fallback.py list         فحص الجميع وعرض الحالات (بلا تبديل)
    python3 scripts/provider-fallback.py list --json  نفسه بصيغة JSON (لواجهة /fallback)
    python3 scripts/provider-fallback.py auto         آلي: تعطل النشط → أول سليم في السلسلة
    python3 scripts/provider-fallback.py auto --chain groq,gemini
                                                      آلي بترتيب سلسلة مخصص
    python3 scripts/provider-fallback.py switch groq  تبديل يدوي (نفس switch-provider، ببايثون)
    python3 scripts/provider-fallback.py watch        مراقبة مستمرة: فحص كل 15 دقيقة
                                                      وتحويل آلي عند التعطل (سجل في
                                                      .provider-fallback.log)

ما الذي يبدّله بالضبط (ولا يلمس غيره):
    1) opencode.json            ← نسخة حرفية من configs/<المزود>.json (مع نسخة احتياطية)
    2) سطر model: في 11 وكيل    ← 8 وكلاء تنفيذ + 3 وكلاء تحليل (.opencode/agent/*.md)

يعتمد مكتبة النظام القياسية فقط (urllib) — لا يطلب تثبيت شيء.
"""
import argparse
import concurrent.futures
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

# ------------------------------------------------------------------ إعداد

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# إخراج UTF-8 آمن على طرفيات ويندوز
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TIMEOUT = 12  # ثانية لكل فحص

# الوكلاء — v3.9: سياسة الموديل الموحّد (كل الوكلاء على الموديل نفسه)
ALL_AGENTS = ["director", "svt-editor", "storyboard-architect", "motion-designer",
              "manim-animator", "blender-artist", "scientific-reviewer",
              "render-engineer", "voice-engineer", "mastering-engineer",
              "social-exporter", "deep-agent", "academic-reference"]

# الموديل الموحّد لكل مزود (v3.9) — رؤية + تحليل + كود حيث توفر
MODELS = {
    "deepseek":   {"unified": "deepseek/deepseek-chat"},
    "console":    {"unified": "opencode/nemotron-3.5-super-vl-free"},
    "openrouter": {"unified": "openrouter/nvidia/nemotron-3-ultra-550b-a55b:free"},
    "gemini":     {"unified": "google/gemini-pro-latest"},
    "groq":       {"unified": "groq/openai/gpt-oss-120b"},
    "ollama":     {"unified": "ollama/qwen3:14b"},
}

DESCRIPTIONS = {
    "console":    "موديلات OpenCode المجانية — بلا أي مفتاح خارجي (تتطلب /connect مرة واحدة)",
    "openrouter": "موديلات مجانية عبر OpenRouter — 50 طلباً/يوم (1000 بعد شحن 10$)",
    "gemini":     "Google Gemini — مفتاح مجاني من AI Studio بحدود يومية ضيقة",
    "groq":       "Groq — مفتاح مجاني، أسرع خيار على الإطلاق",
    "ollama":     "موديلات محلية على جهازك — مجاني بلا حدود وبلا إنترنت (يتطلب تشغيلاً)",
    "deepseek":   "DeepSeek API — النسخة المدفوعة الأصلية (DEEPSEEK_API_KEY)",
}

# نقاط نهاية API المتوافقة مع OpenAI (قابلة للتجاوز بمتغير EDUAI_BASE_<NAME>
# لأجل البروكسي أو الاختبار). الموديل المستعمل في الفحص هو موديل التنفيذ نفسه
# الذي سيضبطه التبديل — أي ما نتحقق منه هو حرفياً ما سيعمل.
PROVIDERS = {
    "deepseek": {
        "url": "https://api.deepseek.com/v1/chat/completions",
        "model": "deepseek-chat", "keys": ["DEEPSEEK_API_KEY"], "paid": True,
    },
    "groq": {
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "model": "llama-3.3-70b-versatile", "keys": ["GROQ_API_KEY"], "paid": False,
    },
    "gemini": {
        "url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        "model": "gemini-flash-latest",
        "keys": ["GEMINI_API_KEY", "GOOGLE_API_KEY", "GOOGLE_GENERATIVE_AI_API_KEY"],
        "paid": False,
    },
    "openrouter": {
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "model": "particle-ai/particle-1:free", "keys": ["OPENROUTER_API_KEY"], "paid": False,
    },
    "ollama": {
        "url": "http://localhost:11434/v1/chat/completions",
        "model": "qwen3:14b", "keys": [], "paid": False,
    },
    # console: موديلات OpenCode المجانية تعمل من داخل opencode فقط —
    # لا يمكن فحصها من خارجها، لذا تُعتبر «متاحة افتراضياً» (وهي الحالة
    # الأصلية للقالب) ويكشفها opencode نفسه فوراً إن لم يكن الربط مموهاً.
    "console": {"url": None, "model": None, "keys": [], "paid": False, "builtin": True},
}

# سلسلة الاحتياط بترتيب الأفضلية (المزود المدفوع مستثنى بحكم التعريف)
DEFAULT_CHAIN = ["console", "groq", "gemini", "openrouter", "ollama"]

# بادئات الموديلات في opencode.json لا تطابق دائماً أسماء الجدول:
# "opencode/..." تعني console و"google/..." تعني gemini
ALIASES = {"opencode": "console", "google": "gemini"}

LOG_FILE = os.path.join(ROOT, ".provider-fallback.log")
WATCH_MIN_INTERVAL = 300  # ثانية — أدنى فاصل مراقبة

# ------------------------------------------------------------------ فحص API


def base_url(name):
    p = PROVIDERS[name]
    if p.get("builtin"):
        return None
    override = os.environ.get("EDUAI_BASE_" + name.upper())
    return override or p["url"]


def find_key(name):
    for k in PROVIDERS[name]["keys"]:
        if os.environ.get(k):
            return k
    return None


def log(msg):
    print(msg, flush=True)


def test_provider(name):
    """يرسل طلباً أدنى (توكن واحد) ويعيد قاموس حالة.
    الحالات: ok / ratelimit / auth / balance / modelnotfound / server /
             unreachable / unkeyed / assumed
    """
    p = PROVIDERS[name]
    if p.get("builtin"):
        return {"name": name, "status": "assumed", "code": None, "ms": None,
                "note": "موديلات OpenCode المجانية — تعمل داخل opencode فقط ولا تُفحص خارجياً"}

    if p["keys"] and not find_key(name):
        note = "لا مفتاح في البيئة — إن ربطته عبر opencode auth login فسيعمل داخل opencode"
        authed = opencode_auth_providers()
        if name in authed or (name == "gemini" and "google" in authed) \
                or (name == "console" and "opencode" in authed):
            note = "لا مفتاح في البيئة، لكنه مرتبط داخل opencode (auth) — سيعمل"
        return {"name": name, "status": "unkeyed", "code": None, "ms": None, "note": note}

    url = base_url(name)
    body = json.dumps({"model": p["model"],
                       "messages": [{"role": "user", "content": "ping"}],
                       "max_tokens": 1, "stream": False}).encode()
    headers = {"Content-Type": "application/json",
               "User-Agent": "EDUAI-Motion-Studio-Fallback/2.3"}
    if p["keys"]:
        headers["Authorization"] = "Bearer " + os.environ[find_key(name)]

    t0 = time.time()
    try:
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            resp.read(256)
            return {"name": name, "status": "ok", "code": resp.status,
                    "ms": int((time.time() - t0) * 1000), "note": "يعمل"}
    except urllib.error.HTTPError as e:
        code = e.code
        try:
            detail = e.read(400).decode("utf-8", "replace")
        except Exception:
            detail = ""
        ms = int((time.time() - t0) * 1000)
        if code in (401, 403):
            st, note = "auth", "المفتاح مرفوض أو منتهي"
        elif code == 402:
            st, note = "balance", "الرصيد غير كافٍ (نفد الرصيد المدفوع)"
        elif code == 404:
            st, note = "modelnotfound", f"الموديل غير متاح لدى المزود ({p['model']})"
        elif code == 429:
            st, note = "ratelimit", "تجاوز حد الطلبات مؤقتاً — انتظر أو بدّل"
        elif code >= 500:
            st, note = "server", "الخدمة معطلة لدى المزود"
        else:
            st, note = "server", f"رمز HTTP {code}"
        if detail and len(detail) < 200 and re.search(r"[A-Za-z\u0600-\u06FF]", detail):
            note += f" — {detail}"
        return {"name": name, "status": st, "code": code, "ms": ms, "note": note}
    except Exception as e:
        kind = type(e).__name__
        return {"name": name, "status": "unreachable", "code": None,
                "ms": int((time.time() - t0) * 1000),
                "note": "لا وصول (الخدمة غير مشغّلة أو الشبكة مقطوعة)" if name == "ollama"
                        else f"لا وصول — {kind}"}


_AUTH_CACHE = None


def opencode_auth_providers():
    """(أفضل جهد) أسماء المزودين المرتبطين داخل opencode — لا تفشل أبداً."""
    global _AUTH_CACHE
    if _AUTH_CACHE is not None:
        return _AUTH_CACHE
    _AUTH_CACHE = set()
    try:
        exe = shutil.which("opencode")
        if not exe:
            return _AUTH_CACHE
        r = subprocess.run([exe, "auth", "list"], capture_output=True, text=True,
                           timeout=8)
        text = (r.stdout or "") + (r.stderr or "")
        for line in text.splitlines():
            low = line.strip().lower()
            for pid in ("opencode", "openrouter", "groq", "google", "gemini", "deepseek"):
                if pid in low:
                    _AUTH_CACHE.add(pid)
    except Exception:
        pass
    return _AUTH_CACHE


def test_many(names):
    """فحص متوازٍ بترتيب إخراج ثابت."""
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        results = dict(zip(names, ex.map(test_provider, names)))
    return [results[n] for n in names]


# ------------------------------------------------------------------ الحالة

STATUS_ICON = {"ok": "[+] يعمل", "assumed": "[+] متاح افتراضياً",
               "ratelimit": "[!] تجاوز الحد (429)", "unkeyed": "[?] بلا مفتاح بيئي",
               "auth": "[-] مفتاح مرفوض", "balance": "[-] الرصيد نفد",
               "modelnotfound": "[-] الموديل غير متاح", "server": "[-] الخدمة معطلة",
               "unreachable": "[-] لا وصول"}


def active_provider():
    try:
        with open("opencode.json", encoding="utf-8") as f:
            model = json.load(f).get("model", "")
        prefix = model.split("/")[0] if "/" in model else None
        return ALIASES.get(prefix, prefix)
    except Exception:
        return None


def needs_fallback(status):
    """هل تستدعي حالة المزود النشط تحويلاً؟ الكل عدا السليم والمفترض."""
    return status not in ("ok", "assumed")


def selectable(status):
    """خيارات تُعرض للاختيار اليدوي (أوسع من الآلي: 429 وبلا-مفتاح يدوياً)."""
    return status in ("ok", "assumed", "ratelimit", "unkeyed")


# ------------------------------------------------------------------ التبديل

NEXT_STEPS = {
    "console": "1) شغّل opencode  2) اكتب /connect واختر المزود «OpenCode» وسجّل الدخول (مرة واحدة)",
    "openrouter": "أنشئ مفتاحاً من https://openrouter.ai/keys ثم: opencode auth login ← اختر OpenRouter",
    "gemini": "أنشئ مفتاحاً من https://aistudio.google.com/apikey ثم: opencode auth login ← اختر Google",
    "groq": "أنشئ مفتاحاً من https://console.groq.com/keys ثم: opencode auth login ← اختر Groq",
    "ollama": "ثبّت Ollama من https://ollama.com/download ثم: ollama pull qwen3:14b و ollama pull deepseek-r1:14b",
    "deepseek": "اشتر رصيداً من https://platform.deepseek.com ثم اجعل DEEPSEEK_API_KEY في البيئة",
}


def apply_switch(provider):
    """يطبق التبديل كما يفعل switch-provider.sh تماماً — ويعيد قائمة التحذيرات."""
    warnings = []
    cfg = os.path.join("configs", f"{provider}.json")
    if not os.path.isfile(cfg):
        raise FileNotFoundError(f"configs/{provider}.json غير موجود")

    # نسخة احتياطية من الإعداد الحالي قبل الكتابة
    if os.path.isfile("opencode.json"):
        shutil.copy2("opencode.json", "opencode.json.fallback-bak")

    shutil.copy2(cfg, "opencode.json")

    m = MODELS[provider]
    for agent in ALL_AGENTS:
        _set_agent_model(agent, m["unified"], warnings)
    return warnings


def _set_agent_model(agent, model, warnings):
    path = os.path.join(".opencode", "agent", f"{agent}.md")
    if not os.path.isfile(path):
        warnings.append(f"ملف الوكيل {agent}.md غير موجود — تخطي")
        return
    with open(path, encoding="utf-8") as f:
        content = f.read()
    new = re.sub(r"(?m)^model: .*$", f"model: {model}", content)
    if new == content and not re.search(r"(?m)^model:", content):
        warnings.append(f"الوكيل {agent}.md بلا سطر model: — تخطي")
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)


def report_switch(provider, warnings):
    m = MODELS[provider]
    log("=" * 60)
    log(f" تم التحويل إلى: {provider} — {DESCRIPTIONS[provider]}")
    log("=" * 60)
    log(f"  الموديل الموحّد لكل الوكلاء ({len(ALL_AGENTS)}) → {m['unified']}")
    log("  نسخة الإعداد السابق محفوظة في opencode.json.fallback-bak")
    for w in warnings:
        log(f"  تحذير: {w}")
    log("")
    log("  لتفعيله: أعد تشغيل opencode أو افتح جلسة جديدة.")
    log("  وفي الجلسة الحالية يمكنك أيضاً: /models ثم اختر الموديل الجديد.")
    log(f"  إن لم يكن المزود مربوطاً بعد: {NEXT_STEPS[provider]}")
    log(f"  للعودة إلى المدفوع لاحقاً: python3 scripts/provider-fallback.py switch deepseek")


# ------------------------------------------------------------------ الأوامر


def cmd_check():
    active = active_provider()
    if not active:
        log("لا يمكن قراءة المزود النشط من opencode.json — تأكد أنك في جذر المشروع")
        return 1
    if active not in PROVIDERS:
        log(f"المزود النشط «{active}» خارج جدول المزودين المعروفين — لا يمكن فحصه خارجياً.")
        log("لعرض البدائل المتاحة: python3 scripts/provider-fallback.py list")
        return 1
    log(f"المزود النشط: {active} — {DESCRIPTIONS.get(active, '')}")
    r = test_provider(active)
    icon = STATUS_ICON[r["status"]]
    log(f"الحالة: {icon} {('') if r['status'] in ('ok', 'assumed') else '— ' + r['note']}")
    if r["status"] in ("ok", "assumed"):
        log("لا حاجة لأي تحويل.")
        return 0
    log("")
    log("المزود النشط متعطل — خياراتك:")
    log("  python3 scripts/provider-fallback.py auto    تحويل آلي لأول مزود مجاني سليم")
    log("  python3 scripts/provider-fallback.py         قائمة تفاعلية للاختيار")
    return 1


def cmd_list(as_json=False):
    active = active_provider()
    names = [n for n in PROVIDERS]
    results = test_many(names)
    for r in results:
        r["active"] = (r["name"] == active)
        r["selectable"] = selectable(r["status"])
        r["description"] = DESCRIPTIONS[r["name"]]
    if as_json:
        print(json.dumps({"active": active, "providers": results},
                         ensure_ascii=False, indent=1))
        return 0
    log(f"المزود النشط: {active or 'غير معروف'}")
    for r in results:
        mark = " ← نشط" if r["name"] == active else ""
        extra = f" ({r['ms']}ms)" if r.get("ms") is not None else ""
        log(f"  {STATUS_ICON[r['status']]}  {r['name']:<11} {r['note']}{extra}{mark}")
    log("")
    log("للتحويل الآلي عند التعطل:  python3 scripts/provider-fallback.py auto")
    log("للاختيار اليدوي:           python3 scripts/provider-fallback.py switch <اسم-المزود>")
    return 0


def cmd_auto(chain=None, quiet=False):
    """يعيد (رمز، وصف الحدث): 0=لا حاجة، 2=تم التحويل، 1=فشل بلا بديل."""
    active = active_provider()
    if not active:
        log("لا يمكن قراءة المزود النشط من opencode.json")
        return 1, "تعذر قراءة المزود النشط"

    if active not in PROVIDERS:
        log(f"المزود النشط «{active}» خارج جدول المزودين المعروفين — لا يمكن فحصه.")
        log("لن أحوّل تلقائياً ما لا أستطيع التحقق من تعطله. اعرض الخيارات يدوياً:")
        log("  python3 scripts/provider-fallback.py")
        return 1, f"المزود النشط {active} خارج الجدول — تجاهل"

    if active == "console":
        if not quiet:
            log("المزود النشط هو موديلات OpenCode المجانية أصلاً (console).")
            log("إن واجهتَ حدودها داخل opencode فاختر بديلاً من القائمة:")
            log("  python3 scripts/provider-fallback.py")
        return 0, "النشط console (المجاني) — لا إجراء"

    if not quiet:
        log(f"فحص المزود النشط: {active} ...")
    r = test_provider(active)
    if not needs_fallback(r["status"]):
        if not quiet:
            log(f"  المزود النشط سليم ({STATUS_ICON[r['status']]}) — لا حاجة للتحويل.")
        return 0, "المزود النشط سليم"
    if not quiet:
        log(f"  متعطل: {STATUS_ICON[r['status']]} — {r['note']}")
        log("فحص سلسلة الاحتياط المجانية ...")

    order = [c.strip() for c in (chain or "").split(",") if c.strip()] or DEFAULT_CHAIN
    order = [c for c in order if c != active and c in PROVIDERS]
    results = test_many(order)

    chosen = None
    for res in results:  # الآلي يقبل فقط المضموناً: ok أو assumed
        if res["status"] in ("ok", "assumed"):
            chosen = res
            break
    if chosen is None:
        log("  لا يوجد مزود مجاني سليم قابل للتحقق حالياً:")
        for r in results:
            log(f"    {r['name']:<11} {STATUS_ICON[r['status']]} — {r['note']}")
        log("")
        log("  الحلول اليدوية:")
        log("   - console يتطلب فقط /connect داخل opencode (بلا أي مفتاح خارجي)")
        log("   - أو أنشئ مفتاح Groq مجانياً: https://console.groq.com/keys")
        log("   - أو شغّل Ollama محلياً: https://ollama.com/download")
        return 1, "تعطل النشط ولا بديل سليماً متاحاً"

    log(f"  اختيار آلي: {chosen['name']}")
    try:
        warnings = apply_switch(chosen["name"])
    except Exception as e:
        log(f"فشل تطبيق التحويل: {e}")
        return 1, f"فشل تطبيق التحويل: {e}"
    if not quiet:
        report_switch(chosen["name"], warnings)
    else:
        log(f"تم التحويل إلى {chosen['name']} (وضع هادئ)")
    return 2, f"تعطل النشط ({r['note']}) ← حُوّل آلياً إلى {chosen['name']}"


def cmd_menu():
    # بلا طرفية تفاعلية (تشغيل من وكيل/سكريبت) → انسحب مهذباً نحو list
    if not sys.stdin.isatty():
        log("(لا طرفية تفاعلية — عرض الحالات فقط)")
        return cmd_list()

    active = active_provider()
    names = list(PROVIDERS)
    log("فحص جميع المزودين ...")
    results = test_many(names)

    log("")
    log("الخيارات المتاحة (السليم منها جاهز للاستعمال فوراً):")
    log("")
    numbered = []
    for r in results:
        mark = "  ← نشط" if r["name"] == active else ""
        extra = f" ({r['ms']}ms)" if r.get("ms") is not None else ""
        log(f"  [{len(numbered) + 1}] {r['name']:<11} {STATUS_ICON[r['status']]}{extra}")
        log(f"      {r['note']}{mark}")
        numbered.append(r)
    log("")
    try:
        choice = input("اختر رقماً (أو اسم مزود، أو Enter للإلغاء): ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return 0
    if not choice:
        log("أُلغيت العملية — لم يتغير شيء.")
        return 0

    target = None
    if choice.isdigit() and 1 <= int(choice) <= len(numbered):
        target = numbered[int(choice) - 1]["name"]
    elif choice in PROVIDERS:
        target = choice
    if not target:
        log(f"اختيار غير مفهوم: {choice}")
        return 1

    st = next(r["status"] for r in results if r["name"] == target)
    if not selectable(st):
        log(f"«{target}» غير سليم حالياً — إن أردت التجريب رغم ذلك: "
            f"python3 scripts/provider-fallback.py switch {target}")
        return 1

    try:
        warnings = apply_switch(target)
    except Exception as e:
        log(f"فشل تطبيق التحويل: {e}")
        return 1
    report_switch(target, warnings)
    return 0


def cmd_watch(interval):
    log(f"مراقبة مستمرة كل {interval} ثانية (Ctrl+C للإيقاف). السجل: .provider-fallback.log")
    log("سيُحوَّل الاستوديو آلياً إلى أول مزود مجاني سليم متى تعطل النشط.")
    while True:
        stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            code, event = cmd_auto(quiet=True)
        except Exception as e:
            code, event = 1, f"خطأ: {e}"
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{stamp}] {event} (exit={code})\n")
        if code == 2:
            log(event)
        try:
            time.sleep(interval)
        except KeyboardInterrupt:
            log("أُوقفت المراقبة.")
            return 0


def main():
    ap = argparse.ArgumentParser(
        description="EDUAI Motion Studio — التحويل الاحتياطي للمزود عند تعطله",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", default="menu",
                    choices=["menu", "check", "list", "auto", "switch", "watch"],
                    help="menu (افتراضي): قائمة تفاعلية | check: فحص النشط | "
                         "list: حالات الجميع | auto: تحويل آلي | switch: تبديل يدوي | "
                         "watch: مراقبة مستمرة")
    ap.add_argument("target", nargs="?", default=None,
                    help="اسم المزود لأمر switch (console|groq|gemini|openrouter|ollama|deepseek)")
    ap.add_argument("--chain", default=None,
                    help="ترتيب سلسلة الاحتياط لأمر auto، مثال: groq,gemini,ollama")
    ap.add_argument("--json", action="store_true", help="مع list: إخراج JSON")
    ap.add_argument("--interval", "-i", type=int, default=900,
                    help=f"فاصل المراقبة بالثواني لأمر watch (الأدنى {WATCH_MIN_INTERVAL})")
    args = ap.parse_args()

    if args.command == "check":
        sys.exit(cmd_check())
    if args.command == "list":
        sys.exit(cmd_list(as_json=args.json))
    if args.command == "auto":
        code, _event = cmd_auto(chain=args.chain)
        sys.exit(0 if code in (0, 2) else 1)
    if args.command == "switch":
        if not args.target or args.target not in PROVIDERS:
            log("الاستعمال: provider-fallback.py switch <console|groq|gemini|openrouter|ollama|deepseek>")
            sys.exit(1)
        try:
            warnings = apply_switch(args.target)
        except Exception as e:
            log(f"فشل التبديل: {e}")
            sys.exit(1)
        report_switch(args.target, warnings)
        sys.exit(0)
    if args.command == "watch":
        if args.interval < WATCH_MIN_INTERVAL:
            log(f"الفاصل الأدنى {WATCH_MIN_INTERVAL} ثانية — استعمل قيمة أكبر أو تساوي.")
            sys.exit(1)
        sys.exit(cmd_watch(args.interval))
    sys.exit(cmd_menu())


if __name__ == "__main__":
    main()
