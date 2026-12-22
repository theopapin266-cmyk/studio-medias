# Installation SANS droits administrateur (tout est installé pour ton utilisateur uniquement).
$ErrorActionPreference = "Stop"
$R = Split-Path -Parent $PSScriptRoot
Set-Location $R
Write-Host "== 1/5 Python" -ForegroundColor Cyan
$py = $null
foreach ($c in @("py -3.11", "python")) { try { $v = & cmd /c "$c --version" 2>$null; if ($v -match "3\.1[0-2]") { $py = $c; break } } catch {} }
if (-not $py) {
  Write-Host "Python 3.11 introuvable. Installe-le depuis https://www.python.org/downloads/release/python-3119/ (Windows installer 64-bit)" -ForegroundColor Yellow
  Write-Host "Dans l'installateur : DECOCHE 'Use admin privileges', COCHE 'Add python.exe to PATH', puis 'Install Now'. Ensuite relance ce script." -ForegroundColor Yellow
  exit 1
}
Write-Host "== 2/5 Environnement Python + bibliothèques (10-20 min)" -ForegroundColor Cyan
& cmd /c "$py -m venv .venv"
$vpy = Join-Path $R ".venv\Scripts\python.exe"
& $vpy -m pip install --upgrade pip
& $vpy -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
& $vpy -m pip install chatterbox-tts faster-whisper pycairo numpy scipy opencv-python-headless pillow rembg onnxruntime yt-dlp
Write-Host "== 3/5 ffmpeg (portable)" -ForegroundColor Cyan
$ff = Join-Path $R "outils\ffmpeg"
if (-not (Test-Path "$ff\bin\ffmpeg.exe")) {
  curl.exe -L -o "$env:TEMP\ffmpeg.zip" "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
  New-Item -ItemType Directory -Force "$env:TEMP\ffx" | Out-Null
  tar.exe -xf "$env:TEMP\ffmpeg.zip" -C "$env:TEMP\ffx"
  $d = Get-ChildItem "$env:TEMP\ffx" -Directory | Select-Object -First 1
  Move-Item $d.FullName $ff
}
$p = [Environment]::GetEnvironmentVariable("Path", "User")
if ($p -notlike "*$ff\bin*") { [Environment]::SetEnvironmentVariable("Path", "$ff\bin;$p", "User") }
Write-Host "== 4/5 Police Anton (pour toi seulement)" -ForegroundColor Cyan
$fd = "$env:LOCALAPPDATA\Microsoft\Windows\Fonts"; New-Item -ItemType Directory -Force $fd | Out-Null
Copy-Item "$R\outils\Anton-Regular.ttf" $fd -Force
New-ItemProperty -Path "HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts" -Name "Anton Regular (TrueType)" -Value "$fd\Anton-Regular.ttf" -PropertyType String -Force | Out-Null
Write-Host "== 5/5 Claude Code" -ForegroundColor Cyan
if (-not (Get-Command claude -ErrorAction SilentlyContinue)) { Invoke-RestMethod https://claude.ai/install.ps1 | Invoke-Expression }
Write-Host ""
Write-Host "TERMINE ! Ferme cette fenetre, ouvre un NOUVEAU PowerShell, puis tape :" -ForegroundColor Green
Write-Host "   cd `"$R`"" -ForegroundColor Green
Write-Host "   claude" -ForegroundColor Green
