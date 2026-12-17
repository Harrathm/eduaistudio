#!/usr/bin/env bash
# =============================================================================
#  EDUAI Motion Studio v2.1 — فحص وتجهيز البيئة (Linux / macOS / Git Bash)
#
#  الاستعمال من جذر المشروع:
#    bash scripts/setup.sh
#
#  يفحص الأدوات، يثبّت تبعيات المحركات، يتحقق من مكتبة الأصول —
#  ولا يعدّل أي ملف من ملفات الاستوديو.
# =============================================================================
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

FAIL=0
WARN=0

ok()   { printf '  [OK]     %-12s %s\n' "$1" "$2"; }
warn() { printf '  [WARN]   %-12s %s\n' "$1" "$2"; WARN=$((WARN+1)); }
miss() { printf '  [MISSING] %-11s %s\n' "$1" "$2"; FAIL=$((FAIL+1)); }

ver_ge() { # $1=actual  $2=minimum  (مقارنة أعداد صحيحة)
  [ "${1:-0}" -ge "$2" ]
}

check_tool() { # $1=أمر $2=اسم $3=إلزامي(yes/no) $4=أدنى إصدار(0=تجاهل) $5=أمر الإصدار $6=تلميح
  local exe="$1" label="$2" required="$3" min="$4" probe="$5" hint="$6" found=""
  if command -v "$exe" >/dev/null 2>&1; then
    found="$(command -v "$exe")"
  elif [ "$exe" = "blender" ] && [ -x "/usr/bin/blender" ]; then
    found="/usr/bin/blender"
  fi
  if [ -z "$found" ]; then
    if [ "$required" = "yes" ]; then miss "$label" "$hint"; else warn "$label" "$hint (اختياري)"; fi
    return 0
  fi
  local ver=""
  if [ -n "$probe" ]; then ver="$(eval "$probe" 2>/dev/null | head -1)"; fi
  local major=""
  case "$ver" in
    v*) major="${ver%%.*}"; major="${major#v}" ;;
    [0-9]*) major="${ver%%.*}" ;;
    Blender\ *) major="$(echo "$ver" | awk '{print $2}' | cut -d. -f1)" ;;
    Python\ *) major="$(echo "$ver" | awk '{print $2}' | cut -d. -f1)" ;;
  esac
  if [ "$min" -gt 0 ] && ! ver_ge "${major:-0}" "$min"; then
    miss "$label" "$ver — مطلوب >= $min. $hint"
    return 0
  fi
  ok "$label" "${ver:-موجود}"
  return 0
}

echo
echo "======================================================"
echo " EDUAI Motion Studio v2.1 — فحص البيئة"
echo "======================================================"
echo
echo " 1) الأدوات الأساسية:"
check_tool node     "Node.js"  yes 18 "node --version" "ثبّت LTS من https://nodejs.org"
check_tool npm      "npm"      yes 8  "npm --version"  "يأتي مع Node.js"

# بايثون: مقارنة major.minor (3.10+) — لا تكفي مقارنة الأعداد الكبرى
pyv="$(python3 --version 2>/dev/null | awk '{print $2}')"
py_major="${pyv%%.*}"; py_minor="$(echo "$pyv" | cut -s -d. -f2)"
if [ "${py_major:-0}" -eq 3 ] && [ "${py_minor:-0}" -ge 10 ]; then
  ok "Python" "Python $pyv"
elif [ "${py_major:-0}" -ge 4 ]; then
  ok "Python" "Python $pyv"
else
  miss "Python" "Python ${pyv:-غير مثبت} — مطلوب 3.10+. ثبّت من python.org"
fi

check_tool ffmpeg   "FFmpeg"   yes 0  "ffmpeg -version" "لازم للإتقان والتصدير"
check_tool opencode "OpenCode" yes 0  "opencode --version" "npm install -g opencode-ai@latest"
check_tool git      "Git"      no  0  "git --version"  "اختياري"
check_tool blender  "Blender"  no  0  "blender --version" "المشاهد ثلاثية الأبعاد — blender.org/download"

echo
echo " 2) تبعيات المحركات:"

if [ -d "engines/remotion2d/node_modules" ]; then
  ok "Remotion" "node_modules جاهزة — npm install مُتخطَّى"
else
  echo "       npm install داخل engines/remotion2d (أول مرة فقط)..."
  (cd engines/remotion2d && npm install --no-audit --no-fund >/dev/null 2>&1) \
    && ok "Remotion" "تم التثبيت بنجاح" \
    || warn "Remotion" "فشل npm install — نفّذه يدوياً داخل engines/remotion2d"
fi

echo "       pip install -r requirements.txt (edge-tts + أدوات المصغرات)..."
python3 -m pip install -q -r requirements.txt >/dev/null 2>&1 \
  && ok "Python libs" "edge-tts وأدوات المصغرات جاهزة" \
  || warn "Python libs" "فشل التثبيت — نفّذ يدوياً: python3 -m pip install -r requirements.txt"

echo
echo " 3) التحقق من ملفات الاستوديو:"
python3 scripts/library.py validate 2>&1 | tail -1 | sed 's/^/       /'
python3 scripts/validate.py --all 2>&1 | tail -2 | sed 's/^/       /'

echo
echo "======================================================"
if [ "$FAIL" -gt 0 ]; then
  echo " النتيجة: $FAIL أداة ناقصة — عالج الأسطر [MISSING] أعلاه ثم أعد السكربت"
elif [ "$WARN" -gt 0 ]; then
  echo " النتيجة: البيئة جاهزة (مع تحذيرات اختيارية $WARN)"
else
  echo " النتيجة: البيئة جاهزة بالكامل — ابدأ من QUICKSTART.md"
fi
echo "======================================================"
echo
echo " الخطوات التالية:"
echo "   1) شغّل:  opencode        ثم داخل البرنامج: /connect  (الموديلات المجانية)"
echo "   2) إن كنت على RDP أو بلا GPU: export EDUAI_ENGINE=cycles  (المعاينات على المعالج)"
echo "   3) ابدأ أول درس:  /new-lesson <موضوع الدرس>"
echo "   التفصيل الكامل: INSTALL-WINDOWS.md  و  QUICKSTART.md"
echo
