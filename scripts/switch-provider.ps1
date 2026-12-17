#Requires -Version 5.1
# =============================================================================
#  EDUAI Motion Studio — مبدّل المزود (نسخة PowerShell لجهازك بلا Git Bash)
#
#  الاستعمال من جذر المشروع:
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1            # عرض المزود النشط
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 console    # موديلات OpenCode المجانية (الافتراضي)
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 openrouter # موديلات OpenRouter المجانية
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 gemini     # Google Gemini
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 groq       # Groq
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 ollama     # موديلات محلية
#    powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 deepseek   # DeepSeek API (المدفوع)
#
#  نفس سلوك switch-provider.sh تماماً: ينسخ configs/<مزود>.json إلى opencode.json
#  ويحدّث سطر model: في ملفات الوكلاء الأحد عشر — لا يلمس أي شيء آخر.
# =============================================================================
param(
    [Parameter(Position = 0)]
    [ValidateSet("", "console", "openrouter", "gemini", "groq", "ollama", "deepseek")]
    [string]$Provider = ""
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = Split-Path -Parent $ScriptDir
Set-Location $Root

$CodrerAgents = @(
    "director", "motion-designer", "manim-animator", "blender-artist",
    "render-engineer", "voice-engineer", "mastering-engineer", "social-exporter"
)
$ReasonerAgents = @("svt-editor", "storyboard-architect", "scientific-reviewer")

# ------------------------------------------------------------------ الدوال

function Get-ActiveProvider {
    $json = Get-Content "opencode.json" -Raw -Encoding UTF8 | ConvertFrom-Json
    if ($json.model -and $json.model.Contains("/")) {
        return ($json.model -split "/")[0]
    }
    return "غير معروف"
}

function Describe-Provider($p) {
    switch ($p) {
        "console" { return "موديلات OpenCode المجانية — دون أي مفتاح خارجي (اربط حسابك عبر /connect)" }
        "openrouter" { return "موديلات مجانية عبر مفتاح OpenRouter — 50 طلب/يوم (1000 بعد شحن 10$)" }
        "gemini" { return "Google Gemini — مفتاح مجاني من AI Studio بحدود يومية ضيقة" }
        "groq" { return "Groq — مفتاح مجاني، أسرع خيار على الإطلاق" }
        "ollama" { return "موديلات محلية على جهازك — مجاني بلا حدود وبلا إنترنت" }
        "deepseek" { return "DeepSeek API — النسخة المدفوعة الأصلية (DEEPSEEK_API_KEY)" }
    }
}

function Get-ModelsFor($p) {
    switch ($p) {
        "deepseek" { return @{ coder = "deepseek/deepseek-chat"; reasoner = "deepseek/deepseek-reasoner" } }
        "console" { return @{ coder = "opencode/deepseek-v4.1-flash-free"; reasoner = "opencode/nemotron-3.5-super-vl-free" } }
        "openrouter" { return @{ coder = "openrouter/particle-ai/particle-1:free"; reasoner = "openrouter/nvidia/nemotron-3-ultra-550b-a55b:free" } }
        "gemini" { return @{ coder = "google/gemini-flash-latest"; reasoner = "google/gemini-pro-latest" } }
        "groq" { return @{ coder = "groq/llama-3.3-70b-versatile"; reasoner = "groq/openai/gpt-oss-120b" } }
        "ollama" { return @{ coder = "ollama/qwen3:14b"; reasoner = "ollama/deepseek-r1:14b" } }
    }
}

function Set-AgentModel($agent, $model) {
    $f = Join-Path ".opencode" "agent"
    $f = Join-Path $f "$agent.md"
    if (-not (Test-Path $f)) {
        Write-Host "  تحذير: $f غير موجود — تم التخطي" -ForegroundColor Yellow
        return
    }
    $content = Get-Content $f -Raw -Encoding UTF8
    $updated = $content -replace "(?m)^model: .*", "model: $model"
    # بدون BOM حتى لا تُربك محلل opencode
    [System.IO.File]::WriteAllText((Join-Path $Root $f), $updated, (New-Object System.Text.UTF8Encoding($false)))
}

function Show-NextSteps($p) {
    switch ($p) {
        "console" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) شغّل opencode داخل مجلد المشروع
  2) اكتب /connect واختر المزود «OpenCode» ثم سجّل الدخول بحسابك المجاني
  3) تحقق بأمر /doctor
"@
        }
        "openrouter" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاحاً مجانياً من: https://openrouter.ai/keys
  2) نفّذ: opencode auth login ثم اختر OpenRouter والصق المفتاح
  3) تذكير: الحد اليومي 50 طلباً — يرتفع إلى 1000 بعد شراء رصيد 10$ مرة واحدة
"@
        }
        "gemini" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاح Gemini مجاناً من: https://aistudio.google.com/apikey
  2) نفّذ: opencode auth login ثم اختر Google والصق المفتاح
  3) تنبيه: حدود الطبقة المجانية ضيقة — راجع docs/FREE-MODELS.md
"@
        }
        "groq" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاح Groq مجاناً من: https://console.groq.com/keys
  2) نفّذ: opencode auth login ثم اختر Groq والصق المفتاح
"@
        }
        "ollama" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) ثبت Ollama من: https://ollama.com/download
  2) نزّل الموديلات: ollama pull qwen3:14b  ثم  ollama pull deepseek-r1:14b
  3) تحقق: curl http://localhost:11434/api/tags
     (يُنصح بذاكرة 16GB+ لتشغيل موديلات 14B بأريحية)
"@
        }
        "deepseek" {
            @"
الخطوة التالية (مرة واحدة فقط):
  1) اشتر رصيداً وأنشئ مفتاحاً من: https://platform.deepseek.com
  2) اجعل المفتاح في البيئة: setx DEEPSEEK_API_KEY "sk-..."
  3) أعد تشغيل opencode من نفس الطرفية
"@
        }
    }
}

# ------------------------------------------------------------------ التنفيذ

if (-not $Provider) {
    $active = Get-ActiveProvider
    Write-Host "المزود النشط حالياً: $active"
    Write-Host ("  {0}" -f (Describe-Provider $active))
    Write-Host ""
    Write-Host "للتبديل اختر واحداً من:"
    foreach ($p in @("console", "openrouter", "gemini", "groq", "ollama", "deepseek")) {
        Write-Host ("  scripts\switch-provider.ps1 {0}" -f $p)
        Write-Host ("      ← {0}" -f (Describe-Provider $p))
    }
    Write-Host ""
    Write-Host "الدليل الكامل: docs/FREE-MODELS.md"
    exit 0
}

$configFile = Join-Path "configs" "$Provider.json"
if (-not (Test-Path $configFile)) {
    Write-Host "خطأ: $configFile غير موجود" -ForegroundColor Red
    exit 1
}

$models = Get-ModelsFor $Provider

# 1) تبديل ملف الإعدادات الرئيسي
Copy-Item $configFile "opencode.json" -Force

# 2) تحديث موديلات الوكلاء الأحد عشر
foreach ($a in $CodrerAgents) { Set-AgentModel $a $models.coder }
foreach ($a in $ReasonerAgents) { Set-AgentModel $a $models.reasoner }

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " تم التبديل بنجاح إلى المزود: $Provider" -ForegroundColor Cyan
Write-Host (" {0}" -f (Describe-Provider $Provider)) -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host ("  وكلاء التنفيذ (8)  → {0}" -f $models.coder)
Write-Host ("  وكلاء التحليل (3)  → {0}" -f $models.reasoner)
Write-Host "  الموديل الخفيف (small_model) → مضبوط داخل opencode.json"
Write-Host ""
Show-NextSteps $Provider
