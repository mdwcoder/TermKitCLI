$ErrorActionPreference = "Stop"

$Root = $PSScriptRoot
$Venv = Join-Path $Root ".venv"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) { throw "Python 3.10+ is required." }
python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)"
if ($LASTEXITCODE -ne 0) { throw "Python 3.10+ is required." }

if (Get-Command pipx -ErrorAction SilentlyContinue) {
    pipx install $Root --force
    Write-Host "Installed with pipx. Run: termkitcli --help"
    exit 0
}

if (-not (Test-Path (Join-Path $Venv "Scripts\python.exe"))) {
    python -m venv $Venv
}

$VenvPython = Join-Path $Venv "Scripts\python.exe"
& $VenvPython -m pip install $Root
Write-Host "Installed in local venv."
Write-Host "Run: $Venv\Scripts\termkitcli.exe --help"
