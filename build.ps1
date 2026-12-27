# Builds the ZIP for photographers without Python. Needs Python 3.11 or newer.
# Run: powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$py = '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { py -3 -m venv .venv }
& $py -m pip install -q --disable-pip-version-check pyinstaller==6.22.3
if ($LASTEXITCODE) { throw 'pip failed' }
& $py -B -W ignore tests\test_ingest.py
if ($LASTEXITCODE) { throw 'tests failed' }
# WeddingCardIngest.exe is the window; ingest.exe is the same program for the command line. They share _internal.
foreach ($x in @('WeddingCardIngest', '--noconsole', 'window.py'), @('ingest', '--console', 'ingest.py')) {
  & $py -m PyInstaller --noconfirm --clean --log-level WARN --onedir $x[1] --name $x[0] `
    --distpath build\dist --workpath "build\work_$($x[0])" --specpath build $x[2]
  if ($LASTEXITCODE) { throw 'PyInstaller failed' }
}
$out = 'build\zip\WeddingCardIngest'
if (Test-Path build\zip) { Remove-Item build\zip -Recurse -Force }
New-Item -ItemType Directory build\zip | Out-Null
Copy-Item build\dist\WeddingCardIngest $out -Recurse
Copy-Item build\dist\ingest\* $out -Recurse -Force
Copy-Item LICENSE, README.md, README.ro.md $out
& $py -c "import shutil; shutil.make_archive('build/WeddingCardIngest', 'zip', 'build/zip')"
Get-Item build\WeddingCardIngest.zip | Select-Object Name, Length
