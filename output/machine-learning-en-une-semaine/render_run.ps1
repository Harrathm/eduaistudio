$ErrorActionPreference = 'Continue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$root = 'E:\projects\eduai-motion-studio-v2.6'
$slug = 'machine-learning-en-une-semaine'
$outDir = Join-Path $root "output\$slug\render"
$scenesDir = Join-Path $outDir 'scenes'
New-Item -ItemType Directory -Force -Path $scenesDir | Out-Null
$log = Join-Path $outDir 'render.log'
"START $(Get-Date -Format o)" | Set-Content $log -Encoding utf8

$remotionIds = @(
  @{id='S01-intro'; out='S01.mp4'},
  @{id='S02-objectives'; out='S02.mp4'},
  @{id='S03-concept'; out='S03.mp4'},
  @{id='S04-concept'; out='S04.mp4'},
  @{id='S05-concept'; out='S05.mp4'},
  @{id='S07-concept'; out='S07.mp4'},
  @{id='S08-concept'; out='S08.mp4'},
  @{id='S09-concept'; out='S09.mp4'},
  @{id='S10-concept'; out='S10.mp4'},
  @{id='S11-concept'; out='S11.mp4'},
  @{id='S12-concept'; out='S12.mp4'},
  @{id='S13-quiz'; out='S13.mp4'},
  @{id='S14-summary'; out='S14.mp4'},
  @{id='S15-outro'; out='S15.mp4'}
)

$fails = @()
foreach ($s in $remotionIds) {
  $dest = Join-Path $scenesDir $s.out
  if (Test-Path $dest) {
    $sz = (Get-Item $dest).Length
    if ($sz -gt 100000) { "SKIP $($s.id) exists size=$sz" | Add-Content $log -Encoding utf8; continue }
  }
  "RENDER $($s.id) -> $dest" | Add-Content $log -Encoding utf8
  Push-Location (Join-Path $root 'engines\remotion2d')
  & node node_modules\@remotion\cli\remotion-cli.js render src/index.tsx $($s.id) $dest --codec=h264 --crf=18 2>&1 | Add-Content $log -Encoding utf8
  $ec = $LASTEXITCODE
  Pop-Location
  if ($ec -ne 0 -or -not (Test-Path $dest)) {
    "FAIL $($s.id) exit=$ec" | Add-Content $log -Encoding utf8
    $fails += $s.id
  } else {
    $sz = (Get-Item $dest).Length
    "OK $($s.id) size=$sz" | Add-Content $log -Encoding utf8
  }
}

# Copy S06
$s06src = Join-Path $root "output\$slug\scenes\S06-process\S06.mp4"
$s06dst = Join-Path $scenesDir 'S06.mp4'
if (Test-Path $s06src) {
  Copy-Item $s06src $s06dst -Force
  "OK S06 copy" | Add-Content $log -Encoding utf8
} else {
  "FAIL S06 missing $s06src" | Add-Content $log -Encoding utf8
  $fails += 'S06'
}

# Concat
$concat = Join-Path $outDir 'scenes.txt'
$lines = @()
for ($i=1; $i -le 15; $i++) {
  $name = ('S{0:D2}.mp4' -f $i)
  $p = (Join-Path $scenesDir $name).Replace('\','/')
  $lines += "file '$p'"
}
$lines | Set-Content $concat -Encoding ascii
$merged = Join-Path $outDir 'merged.mp4'
"CONCAT -> $merged" | Add-Content $log -Encoding utf8
& ffmpeg -y -f concat -safe 0 -i $concat -c copy $merged 2>&1 | Add-Content $log -Encoding utf8
if ($LASTEXITCODE -ne 0) { "FAIL concat" | Add-Content $log -Encoding utf8; $fails += 'concat' } else { "OK concat" | Add-Content $log -Encoding utf8 }

$final = Join-Path $outDir "${slug}_1080p.mp4"
if (Test-Path $merged) { Copy-Item $merged $final -Force; "OK final $final" | Add-Content $log -Encoding utf8 }
# probe
if (Test-Path $final) {
  "PROBE" | Add-Content $log -Encoding utf8
  & ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,nb_frames,avg_frame_rate -of default=nw=1 $final 2>&1 | Add-Content $log -Encoding utf8
}
"FAILS=$($fails -join ',')" | Add-Content $log -Encoding utf8
"END $(Get-Date -Format o)" | Add-Content $log -Encoding utf8
