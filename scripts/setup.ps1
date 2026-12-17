#Requires -Version 5.1
<#
  EDUAI Motion Studio v2.2 — فحص وتجهيز البيئة على جهازك (Windows)
  =================================================================
  الاستعمال من جذر المشروع:
    powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
  الخيارات:
    -SkipNpm   تخطَّى npm install لمحرك Remotion
    -SkipPip   تخطَّى pip install للأدوات الاختيارية

  يفحص الأدوات، يثبّت تبعيات المحركات، يتحقق من مكتبة الأصول —
  ولا يعدّل أي ملف من ملفات الاستوديو.
#>
param(
    [switch]$SkipNpm,
    [switch]$SkipPip,
    [switch]$Install
)

$ErrorActionPreference = "Continue"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Root = Split-Path -Parent $ScriptDir
Set-Location $Root

$script:Fail = 0
$script:Warn = 0

function Write-Row($status, $label, $detail) {
    if ($status -eq "OK")     { $c = "Green" }
    elseif ($status -eq "WARN") { $c = "Yellow" }
    else { $c = "Red" }
    Write-Host ("  [{0}] {1}" -f $status.PadRight(7), $label.PadRight(12)) -ForegroundColor $c -NoNewline
    Write-Host $detail
}

function Get-Major($text) {
    if ($text -match "(\d+)\.(\d+)") { return [int]$Matches[1] }
    return $null
}

function Refresh-Path {
    # بعد تثبيت winget لا ترى الجلسة الحالية الأدوات — نجمع PATH من جديد
    $m = [System.Environment]::GetEnvironmentVariable('Path', 'Machine')
    $u = [System.Environment]::GetEnvironmentVariable('Path', 'User')
    $parts = @()
    foreach ($seg in (($m, $u, $env:Path) -join ';') -split ';') {
        if ($seg -and ($parts -notcontains $seg)) { $parts += $seg }
    }
    $env:Path = $parts -join ';'
}

function Find-RealPython {
    # يتجاهل وهم Microsoft Store (WindowsApps\python) الذي يفتح المتجر فقط
    foreach ($cand in @('python', 'py')) {
        $cmd = Get-Command $cand -ErrorAction SilentlyContinue
        if ($cmd -and ($cmd.Source -notmatch 'WindowsApps\\python')) {
            try {
                if ($cand -eq 'py') {
                    $v = & py -3 --version 2>&1
                    if ($LASTEXITCODE -eq 0 -and $v -match 'Python 3\.') {
                        return @{ Exe = 'py'; Args = @('-3') }
                    }
                } else {
                    $v = & $cmd.Source --version 2>&1
                    if ($LASTEXITCODE -eq 0 -and $v -match 'Python 3\.') {
                        return @{ Exe = $cmd.Source; Args = @() }
                    }
                }
            } catch {}
        }
    }
    foreach ($pat in @(
        "$env:LOCALAPPDATA\Programs\Python\Python3*",
        'C:\Python3*',
        'C:\Program Files\Python3*'
    )) {
        foreach ($d in (Get-ChildItem $pat -Directory -ErrorAction SilentlyContinue |
                        Sort-Object Name -Descending)) {
            $exe = Join-Path $d.FullName 'python.exe'
            if (Test-Path $exe) { return @{ Exe = $exe; Args = @() } }
        }
    }
    return $null
}

function Has-SystemBin($name) {
    # ffmpeg عبر winget يُرى من روابط Links حتى لو لم يُحدَّث PATH
    if (Get-Command $name -ErrorAction SilentlyContinue) { return $true }
    $la = $env:LOCALAPPDATA
    if ($la) {
        if (Test-Path (Join-Path $la "Microsoft\WinGet\Links\$name.exe")) { return $true }
        $pkgRoot = Join-Path $la 'Microsoft\WinGet\Packages'
        if (Test-Path $pkgRoot) {
            $hit = Get-ChildItem (Join-Path $pkgRoot 'Gyan.FFmpeg*') -Recurse `
                -Filter "$name.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
            if ($hit) { return $true }
        }
    }
    return $false
}

function Check-Tool {
    param($Exe, $Label, [scriptblock]$Probe, [bool]$Required, [int]$MinMajor, [string]$Hint, [string[]]$AltPaths = @())
    $path = $null
    $cmd = Get-Command $Exe -ErrorAction SilentlyContinue
    if ($cmd) { $path = $cmd.Source }
    if (-not $path -and $AltPaths.Count -gt 0) {
        foreach ($p in $AltPaths) { if (Test-Path $p) { $path = $p; break } }
    }
    if (-not $path) {
        if ($Required) {
            $script:Fail++
            Write-Row "MISSING" $Label $Hint
        } else {
            $script:Warn++
            Write-Row "WARN" $Label "$Hint (اختياري)"
        }
        return $null
    }
    $verText = ""
    if ($Probe) {
        try {
            $out = & $Probe
            if ($out) { $verText = (@($out)[0]).ToString() }
        } catch { $verText = "" }
    }
    if ($MinMajor -gt 0) {
        $major = Get-Major $verText
        if ($null -eq $major -or $major -lt $MinMajor) {
            $script:Fail++
            Write-Row "OLD" $Label "$verText — مطلوب >= $MinMajor. $Hint"
            return $path
        }
    }
    Write-Row "OK" $Label $verText
    return $path
}

Write-Host ""
Write-Host "======================================================" -ForegroundColor Cyan
Write-Host " EDUAI Motion Studio v2.2 — فحص البيئة على جهازك" -ForegroundColor Cyan
Write-Host "======================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host " 1) الأدوات الأساسية:" -ForegroundColor White

Refresh-Path
$hasWinget = [bool](Get-Command winget -ErrorAction SilentlyContinue)
$missingManual = @()

$null = Check-Tool -Exe "node" -Label "Node.js" -Probe { node --version } -Required $true -MinMajor 18 `
    -Hint "ثبّت LTS من https://nodejs.org أو: winget install OpenJS.NodeJS.LTS"
if (-not (Get-Command node -ErrorAction SilentlyContinue) -and $Install -and $hasWinget) {
    Write-Host "       تثبيت Node.js LTS عبر winget..."
    winget install -e --id OpenJS.NodeJS.LTS --accept-package-agreements --accept-source-agreements
    Refresh-Path
}

$null = Check-Tool -Exe "npm" -Label "npm" -Probe { npm --version } -Required $true -MinMajor 8 `
    -Hint "يأتي مع Node.js — أعد فتح الطرفية بعد التثبيت"

# بايثون: كشف حقيقي يتجاهل وهم المتجر (v2.2 — Find-RealPython)
$pyInfo = Find-RealPython
$pyPath = $null
$pyMajor = 0; $pyMinor = 0
if ($pyInfo) {
    $pyPath = $pyInfo.Exe
    $pyVer = ""
    try { $pyVer = (& $pyInfo.Exe @($pyInfo.Args + '--version') | Select-Object -First 1).ToString() } catch { $pyVer = "" }
    if ($pyVer -match "Python\s+(\d+)\.(\d+)") {
        $pyMajor = [int]$Matches[1]; $pyMinor = [int]$Matches[2]
    }
    if (($pyMajor -eq 3 -and $pyMinor -ge 10) -or $pyMajor -ge 4) {
        Write-Row "OK" "Python" "$pyVer"
    } else {
        $script:Fail++
        Write-Row "OLD" "Python" "$pyVer — مطلوب 3.10+. ثبّت من https://python.org أو: winget install Python.Python.3.12"
    }
} elseif ($Install -and $hasWinget) {
    Write-Host "       تثبيت Python 3.12 عبر winget..."
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    Refresh-Path
    $pyInfo = Find-RealPython
    if ($pyInfo) {
        $pyPath = $pyInfo.Exe
        $pyMajor = 3; $pyMinor = 12
        Write-Row "OK" "Python" "ثُبّت الآن ($pyPath)"
    } else {
        $script:Fail++
        Write-Row "MISSING" "Python" "فشل التثبيت — ثبّت يدوياً من https://python.org (وأضفه إلى PATH)"
    }
} else {
    $script:Fail++
    Write-Row "MISSING" "Python" "ثبّت 3.10+ من https://python.org أو: winget install Python.Python.3.12"
}

# تنبيه خاص: Manim لا يدعم بايثون 3.13+
if ($pyPath -and $pyMajor -ge 3 -and $pyMinor -ge 13) {
    Write-Host "       ملاحظة: بايثون $pyMajor.$pyMinor — أداة Manim الاختيارية تدعم حتى 3.12 فقط."
    Write-Host "       سكربتات الاستوديو الأساسية تعمل بلا مشاكل على هذا الإصدار."
    Write-Host "       لManim لاحقاً: أنشئ بيئة منفصلة py -3.12 -m venv engines\manim\.venv"
}

if (Has-SystemBin 'ffmpeg') {
    $null = Check-Tool -Exe "ffmpeg" -Label "FFmpeg" -Probe { ffmpeg -version } -Required $true -MinMajor 0 `
    -Hint "ثبّت من https://ffmpeg.org أو: winget install Gyan.FFmpeg (لازم للإتقان والتصدير)"
} else {
    if ($Install -and $hasWinget) {
        Write-Host "       تثبيت FFmpeg عبر winget..."
        winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
        Refresh-Path
        if (Has-SystemBin 'ffmpeg') {
            Write-Row "OK" "FFmpeg" "ثُبّت الآن (تصل إليه سكربتات v2.2 عبر ffmpeg_util)"
        } else {
            $script:Fail++
            Write-Row "MISSING" "FFmpeg" "أعد فتح الطرفية أو ثبّت يدوياً من https://ffmpeg.org"
        }
    } else {
        $script:Fail++
        Write-Row "MISSING" "FFmpeg" "ثبّت من https://ffmpeg.org أو: winget install Gyan.FFmpeg (أو أعد التشغيل مع -Install)"
    }
}

$null = Check-Tool -Exe "opencode" -Label "OpenCode" -Probe { opencode --version } -Required $true -MinMajor 0 `
    -Hint "ثبّت: npm install -g opencode-ai@latest"

$null = Check-Tool -Exe "git" -Label "Git" -Probe { git --version } -Required $false -MinMajor 0 `
    -Hint "اختياري — للتحكم بالإصدارات فقط"

$blender = Check-Tool -Exe "blender" -Label "Blender" -Probe { blender --version } -Required $false -MinMajor 0 `
    -Hint "المشاهد ثلاثية الأبعاد — blender.org/download (نستعمل 4.5 LTS)" `
    -AltPaths @(
        "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe",
        "C:\Program Files\Blender Foundation\Blender 4.4\blender.exe",
        "C:\Program Files\Blender Foundation\Blender 4.3\blender.exe",
        "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
    )

Write-Host ""
Write-Host " 2) تبعيات المحركات:" -ForegroundColor White

if (-not $SkipNpm) {
    $remotionDir = Join-Path $Root "engines\remotion2d"
    if (Test-Path (Join-Path $remotionDir "node_modules")) {
        Write-Row "OK" "Remotion" "node_modules جاهزة — npm install مُتخطَّى (احذفها لإعادة التثبيت)"
    } elseif ($env:SkipNpmResult -ne "1") {
        Write-Host "       npm install داخل engines\remotion2d (أول مرة فقط، قد يدوم دقيقتين)..."
        Push-Location $remotionDir
        & npm install --no-audit --no-fund 2>&1 | ForEach-Object { Write-Host "       $_" -ForegroundColor DarkGray }
        Pop-Location
        if ($LASTEXITCODE -eq 0) { Write-Row "OK" "Remotion" "تم التثبيت بنجاح" }
        else { $script:Warn++; Write-Row "WARN" "Remotion" "فشل npm install — نفّذه يدوياً داخل engines\remotion2d" }
    }
} else {
    Write-Row "WARN" "Remotion" "-SkipPip: تثبيت npm مُتخطَّى"
}

if (-not $SkipPip) {
    if (-not $pyInfo) {
        Write-Row "WARN" "Python libs" "لا بايثون حقيقي — عالج خطوة Python أولاً"
    } else {
        # v2.2: نفحص الحزم قبل التنزيل — لا نعيد تثبيت الموجود
        $pyExe = $pyInfo.Exe; $pyExtra = $pyInfo.Args
        $checkCode = @'
import importlib.metadata as m
req = ['edge-tts', 'cairosvg']
miss = []
for pkg in req:
    try:
        m.version(pkg)
    except m.PackageNotFoundError:
        miss.append(pkg)
print(' '.join(miss))
'@
        $missRaw = ($checkCode | & $pyExe @pyExtra - 2>$null)
        $missPkgs = @($missRaw -split '\s+' | Where-Object { $_ })
        if ($missPkgs.Count -gt 0) {
            Write-Host "       pip install: $($missPkgs -join ', ') (الناقص فقط)..."
            & $pyExe @pyExtra -m pip install -q --disable-pip-version-check @missPkgs 2>&1 |
                ForEach-Object { Write-Host "       $_" -ForegroundColor DarkGray }
            if ($LASTEXITCODE -eq 0) { Write-Row "OK" "Python libs" "ثُبّت الناقص ($($missPkgs -join ', '))" }
            else { $script:Warn++; Write-Row "WARN" "Python libs" "فشل التثبيت — نفّذ يدوياً: python -m pip install -r requirements.txt" }
        } else {
            Write-Row "OK" "Python libs" "كل الحزم الأساسية موجودة — لا تنزيل"
        }
        # أدوات v2.2 الاختيارية: نبّه فقط دون فشل
        Write-Host "       (اختياري لمزايا v2.2: faster-whisper للمزامنة الدقيقة، numpy+scipy للمؤثرات، opencv-python+pillow لقص الصور)" -ForegroundColor DarkGray
    }
} else {
    Write-Row "WARN" "Python libs" "-SkipPip: تثبيت pip مُتخطَّى"
}

if ($blender) {
    Write-Row "OK" "Blender lib" "مكتبة الأعضاء engines\blender\library جاهزة (16 بنّاء بارامتري)"
}

Write-Host ""
Write-Host " 3) التحقق من ملفات الاستوديو:" -ForegroundColor White

Push-Location $Root
if ($pyInfo) {
    & $pyInfo.Exe @($pyInfo.Args + 'scripts\library.py') validate 2>&1 | Select-Object -Last 2 | ForEach-Object { Write-Host "       $_" }
    & $pyInfo.Exe @($pyInfo.Args + 'scripts\validate.py') --all 2>&1 | Select-Object -Last 3 | ForEach-Object { Write-Host "       $_" }
} else {
    & python scripts\library.py validate 2>&1 | Select-Object -Last 2 | ForEach-Object { Write-Host "       $_" }
    & python scripts\validate.py --all 2>&1 | Select-Object -Last 3 | ForEach-Object { Write-Host "       $_" }
}
Pop-Location

Write-Host ""
Write-Host "======================================================" -ForegroundColor Cyan
if ($missingManual.Count -gt 0) {
    Write-Host " النتيجة: أدوات تحتاج تثبيتاً يدوياً (أو أعد التشغيل مع -Install):" -ForegroundColor Yellow
    foreach ($m in $missingManual) { Write-Host "   - $m" -ForegroundColor Yellow }
} elseif ($script:Fail -gt 0) {
    Write-Host " النتيجة: $script:Fail أداة ناقصة — عالج الأسطر [MISSING] أعلاه ثم أعد السكربت" -ForegroundColor Red
} elseif ($script:Warn -gt 0) {
    Write-Host " النتيجة: البيئة جاهزة (مع تحذيرات اختيارية $script:Warn)" -ForegroundColor Yellow
} else {
    Write-Host " النتيجة: البيئة جاهزة بالكامل — ابدأ من QUICKSTART.md" -ForegroundColor Green
}
Write-Host "======================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host " الخطوات التالية:"
Write-Host "   1) شغّل:  opencode        ثم داخل البرنامج: /connect  (الموديلات المجانية)"
Write-Host "   2) إن كنت على RDP أو بلا GPU: setx EDUAI_ENGINE ""cycles""  (المعاينات على المعالج)"
Write-Host "   3) ابدأ أول درس:  /new-lesson <موضوع الدرس>"
Write-Host "   التفصيل الكامل: INSTALL-WINDOWS.md  و  QUICKSTART.md"
Write-Host ""
