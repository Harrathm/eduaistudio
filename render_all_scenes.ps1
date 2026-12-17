$ErrorActionPreference = "Continue"
$root = "E:\eduai-motion-studio-v3.8.1"
$lesson = "$root\output\creation-cours-en-ligne"
$scenesDir = "$lesson\scenes"
$log = "$lesson\render\render_log.txt"
$renderDir = "$lesson\render\scenes"

$sb = Get-Content "$lesson\storyboard.json" -Raw | ConvertFrom-Json
$scenes = @()
foreach ($s in $sb.scenes) {
    $sid = $s.id
    $folder = (Get-ChildItem $scenesDir -Filter "S$sid-*" | Select-Object -First 1).Name
    $sceneJsonPath = Join-Path $scenesDir $folder "scene.json"
    $data = Get-Content $sceneJsonPath -Raw | ConvertFrom-Json
    $rc = $data.renderCommand
    $npxPart = $rc -replace '^cd engines/remotion2d && ',''
    $out = Join-Path $renderDir "$sid.mp4"
    $scenes += @{id=$sid; folder=$folder; rc=$npxPart; out=$out}
}

Set-Location "$root\engines\remotion2d"
New-Item -ItemType Directory -Path $renderDir -Force | Out-Null
Add-Content $log "=== DÉBUT RENDU COMPLET $(Get-Date) ==="
Add-Content $log "Nombre de scènes à rendre: $($scenes.Count)"

$failures = @()
foreach ($s in $scenes) {
    $logfile = "$($s.out).render.log"
    Add-Content $log "--- $($s.id) : $($s.folder) ---"
    Add-Content $log "CMD: $($s.rc)"
    cmd /c """$($s.rc)"" > ""$logfile"" 2>&1"
    $code = $LASTEXITCODE
    if ($code -eq 0 -and (Test-Path $s.out)) {
        $size = (Get-Item $s.out).Length
        Add-Content $log "OK $($s.id) - $size octets"
    } else {
        Add-Content $log "ECHEC $($s.id) - code sortie $code"
        $failures += $s.id
    }
}

Add-Content $log "=== FIN RENDU $(Get-Date) ==="
if ($failures.Count -gt 0) {
    Add-Content $log "ÉCHECS: $($failures -join ', ')"
    exit 1
} else {
    Add-Content $log "TOUTES LES SCÈNES RENDUES AVEC SUCCÈS"
    exit 0
}
