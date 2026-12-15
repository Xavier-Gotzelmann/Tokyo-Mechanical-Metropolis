# Run from this checkout in PowerShell 7 on Windows.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
function Invoke-TokyoStep {
    param([string]$Command, [string[]]$Arguments)
    & $Command @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Command exited with $LASTEXITCODE" }
}
if (!(Test-Path .venv\Scripts\python.exe)) {
    Invoke-TokyoStep python @('-m','venv','.venv')
}
$python = '.\.venv\Scripts\python.exe'
$env:PYTHONUTF8 = '1'
Invoke-TokyoStep $python @('-c','import sys; assert sys.version_info[:2] == (3,12), "Use Python 3.12"')
Invoke-TokyoStep $python @('-m','pip','install','-r','requirements.txt')
foreach ($folder in @('work/log','work/previews','work/Tokyo/Scenes','work/bpydeps')) {
    New-Item -ItemType Directory -Path $folder -Force | Out-Null
}
# Blender 5.2.3 ships its own CPython 3.13 and NumPy.
Invoke-TokyoStep $python @('-m','pip','install','--no-deps','--only-binary=:all:','--python-version','3.13','--target','work/bpydeps','shapely==2.2.0','mapbox-earcut==2.1.0')
if (!(Test-Path 'work/Tokyo/Assets/Type/Cormorant-610.ttf')) {
    Invoke-TokyoStep $python @('work/Tokyo/Source/fonts.py')
}
if (!(Test-Path 'work/Tokyo/Assets/Bench/Atelier.hdr')) {
    Invoke-TokyoStep $python @('work/Tokyo/Source/substrates.py')
}
Invoke-TokyoStep $python @('work/Tokyo/Source/call.py','health')
