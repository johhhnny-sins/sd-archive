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
# SDArchive.exe is the window; ingest.exe is the same program for the command line. They share _internal.
# Both are built at the same time, each with its own PyInstaller cache.
$jobs = foreach ($x in @('SDArchive', '--noconsole', 'window.py'), @('ingest', '--console', 'ingest.py')) {
  $env:PYINSTALLER_CONFIG_DIR = "$PSScriptRoot\build\cache_$($x[0])"
  $p = Start-Process $py -NoNewWindow -PassThru -ArgumentList "-m PyInstaller --noconfirm --clean --log-level WARN --onedir $($x[1]) --name $($x[0]) --distpath build\dist --workpath build\work_$($x[0]) --specpath build $($x[2])"
  $null = $p.Handle   # without this, ExitCode stays empty
  $p
}
$jobs | Wait-Process
if ($jobs | Where-Object { $_.ExitCode -ne 0 }) { throw 'PyInstaller failed' }
$out = 'build\zip\SDArchive'
if (Test-Path build\zip) { Remove-Item build\zip -Recurse -Force }
New-Item -ItemType Directory build\zip | Out-Null
Copy-Item build\dist\SDArchive $out -Recurse
Copy-Item build\dist\ingest\* $out -Recurse -Force
Copy-Item LICENSE, README.md, README.ro.md $out
& $py -c "import shutil; shutil.make_archive('build/SDArchive', 'zip', 'build/zip')"
Get-Item build\SDArchive.zip | Select-Object Name, Length
