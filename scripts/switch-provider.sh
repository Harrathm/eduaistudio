#!/usr/bin/env bash
# =============================================================================
#  EDUAI Motion Studio — مبدّل المزود (نسخة مجانية ⇄ نسخة مدفوعة)
#
#  الاستعمال (من جذر المشروع):
#    ./scripts/switch-provider.sh              عرض المزود النشط والخيارات
#    ./scripts/switch-provider.sh console      موديلات OpenCode المجانية (الافتراضي)
#    ./scripts/switch-provider.sh openrouter   موديلات OpenRouter المجانية
#    ./scripts/switch-provider.sh gemini       Google Gemini (مجاني بمحدودية)
#    ./scripts/switch-provider.sh groq         Groq (مجاني وسريع جداً)
#    ./scripts/switch-provider.sh ollama       موديلات محلية على جهازك (مجاني)
#    ./scripts/switch-provider.sh deepseek     DeepSeek API (النسخة المدفوعة)
#
#  ماذا يفعل؟
#    1) ينسخ configs/<المزود>.json إلى opencode.json (المزود + الموديل الافتراضي)
#    2) يحدّث سطر model: في ملفات الوكلاء (.opencode/agent/*.md)
#  لا يلمس أي شيء آخر: الأوامر والمحركات والمخططات ودروسك تبقى كما هي تماماً.
#
#  v3.9 — سياسة الموديل الموحّد: كل الوكلاء على الموديل نفسه (قرار المستخدم).
#  الموديل الموحّد لكل مزود هو الأقوى شاملاً للرؤية والتحليل والكود معاً
#  حيث توفر؛ الرؤية إلزامية لـ scientific-reviewer وdeep-agent (فحص اللقطات)،
#  وعلى المزودين بلا رؤية تعمل المراجعة البصرية على فحوص الكود والبيانات
#  وتبقى لقطات المعاينة للعين البشرية (بوابة بشرية أصلاً).
#
#  يعمل على Linux وmacOS وGit Bash على Windows.
# =============================================================================
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

AVAILABLE="console openrouter gemini groq ollama deepseek"

# v3.9: قائمة واحدة — الموديل الموحّد لكل الوكلاء بلا تمييز تحليلي/تنفيذي
ALL_AGENTS="director svt-editor storyboard-architect motion-designer manim-animator blender-artist scientific-reviewer render-engineer voice-engineer mastering-engineer social-exporter deep-agent academic-reference"

# ------------------------------------------------------------------ دوال

active_provider() {
  local m first
  m="$(sed -n 's/.*"model"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' opencode.json 2>/dev/null || true)"
  first="${m%%$'\n'*}"
  printf '%s' "$first" | cut -d/ -f1
}

describe() {
  case "$1" in
    console | opencode) echo "موديلات OpenCode المجانية — دون أي مفتاح خارجي (اربط حسابك عبر /connect)" ;;
    openrouter) echo "موديلات مجانية عبر مفتاح OpenRouter — 50 طلب/يوم (1000 بعد شحن 10\$)" ;;
    gemini | google) echo "Google Gemini — مفتاح مجاني من AI Studio بحدود يومية ضيقة" ;;
    groq)       echo "Groq — مفتاح مجاني، أسرع خيار على الإطلاق" ;;
    ollama)     echo "موديلات محلية على جهازك — مجاني بلا حدود وبلا إنترنت" ;;
    deepseek)   echo "DeepSeek API — النسخة المدفوعة الأصلية (DEEPSEEK_API_KEY)" ;;
  esac
}

models_for() {
  # v3.9 — موديل واحد موحّد لكل مزود (رؤية + تحليل + كود حيث توفر)
  case "$1" in
    deepseek)   MODEL="deepseek/deepseek-chat" ;;
    console)    MODEL="opencode/nemotron-3.5-super-vl-free" ;;
    openrouter) MODEL="openrouter/nvidia/nemotron-3-ultra-550b-a55b:free" ;;
    gemini)     MODEL="google/gemini-pro-latest" ;;
    groq)       MODEL="groq/openai/gpt-oss-120b" ;;
    ollama)     MODEL="ollama/qwen3:14b" ;;
  esac
}

set_agent_model() { # $1 = اسم الوكيل، $2 = الموديل الجديد
  local f=".opencode/agent/$1.md"
  if [ ! -f "$f" ]; then
    echo "  تحذير: $f غير موجود — تم التخطي"
    return 0
  fi
  sed "s|^model: .*|model: $2|" "$f" > "$f.new" && mv "$f.new" "$f"
}

next_steps() {
  case "$1" in
    console)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) شغّل opencode داخل مجلد المشروع
  2) اكتب /connect واختر المزود «OpenCode» ثم سجّل الدخول بحسابك المجاني
  3) تحقق بأمر /doctor
MSG
      ;;
    openrouter)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاحاً مجانياً من: https://openrouter.ai/keys
  2) من طرفية أخرى نفّذ: opencode auth login ثم اختر OpenRouter والصق المفتاح
  3) تذكير: الحد اليومي 50 طلباً — يرتفع إلى 1000 بعد شراء رصيد 10$ مرة واحدة
MSG
      ;;
    gemini)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاح Gemini مجاناً من: https://aistudio.google.com/apikey
  2) من طرفية أخرى نفّذ: opencode auth login ثم اختر Google والصق المفتاح
  3) تنبيه: حدود الطبقة المجانية ضيقة — راجع docs/FREE-MODELS.md
MSG
      ;;
    groq)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) أنشئ مفتاح Groq مجاناً من: https://console.groq.com/keys
  2) من طرفية أخرى نفّذ: opencode auth login ثم اختر Groq والصق المفتاح
MSG
      ;;
    ollama)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) ثبت Ollama من: https://ollama.com/download
  2) نزّل الموديلات: ollama pull qwen3:14b  ثم  ollama pull deepseek-r1:14b
  3) تحقق: curl http://localhost:11434/api/tags
     (يُنصح بذاكرة 16GB+ لتشغيل موديلات 14B بأريحية)
MSG
      ;;
    deepseek)
      cat <<'MSG'
الخطوة التالية (مرة واحدة فقط):
  1) اشتر رصيداً وأنشئ مفتاحاً من: https://platform.deepseek.com
  2) اجعل المفتاح في البيئة: export DEEPSEEK_API_KEY="sk-..."
  3) أعد تشغيل opencode من نفس الطرفية
MSG
      ;;
  esac
}

# ------------------------------------------------------------------ التنفيذ

if [ "$#" -eq 0 ]; then
  ACTIVE="$(active_provider)"
  echo "المزود النشط حالياً: ${ACTIVE:-غير معروف}"
  if [ -n "${ACTIVE:-}" ]; then describe "$ACTIVE" || true; fi
  echo
  echo "للتبديل اختر واحداً من:"
  for p in $AVAILABLE; do
    echo "  ./scripts/switch-provider.sh $p"
    echo "      ← $(describe "$p")"
  done
  echo
  echo "الدليل الكامل: docs/FREE-MODELS.md"
  exit 0
fi

P="$1"
case " $AVAILABLE " in
  *" $P "*) ;;
  *)
    echo "خطأ: مزود غير معروف «$P»"
    echo "المتاح: $AVAILABLE"
    exit 1
    ;;
esac

CONFIG_FILE="configs/$P.json"
if [ ! -f "$CONFIG_FILE" ]; then
  echo "خطأ: $CONFIG_FILE غير موجود"
  exit 1
fi

models_for "$P"

# 1) تبديل ملف الإعدادات الرئيسي
cp "$CONFIG_FILE" opencode.json

# 2) تحديث موديل الوكلاء — موديل واحد موحّد للجميع
for a in $ALL_AGENTS; do
  set_agent_model "$a" "$MODEL"
done

echo "============================================================"
echo " تم التبديل بنجاح إلى المزود: $P"
describe "$P"
echo "============================================================"
echo
echo "  الموديل الموحّد لكل الوكلاء → $MODEL"
echo "  الموديل الخفيف (small_model) → مضبوط داخل opencode.json"
echo
next_steps "$P"
