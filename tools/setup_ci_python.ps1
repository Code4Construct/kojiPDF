# Install a checksum-pinned patched Python into the ephemeral Actions runner.
# No machine-wide Python installation, registry changes or permanent PATH edits.
$ErrorActionPreference = 'Stop'
if (-not $env:RUNNER_TEMP -or -not $env:GITHUB_PATH -or -not $env:GITHUB_ENV) {
    throw 'This script must run inside GitHub Actions.'
}
$runtimeRoot = Join-Path $env:RUNNER_TEMP 'kojiPDF-python-3.12.16'
$archive = Join-Path $env:RUNNER_TEMP 'kojiPDF-python-3.12.16.tar.gz'
$url = 'https://github.com/astral-sh/python-build-standalone/releases/download/20261208/cpython-3.12.16%2B20261208-x86_64-pc-windows-msvc-install_only.tar.gz'
$expected = 'a5cba4b190026e24b39c7c86393158f3efb13650ae082620470fdc8cdab7bd74'
Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $archive
if ((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) {
    throw 'Python archive SHA256 mismatch; refusing to execute it.'
}
New-Item -ItemType Directory -Path $runtimeRoot -Force | Out-Null
& tar -xzf $archive -C $runtimeRoot
if ($LASTEXITCODE -ne 0) { throw 'Python archive extraction failed.' }
$runtimePython = Join-Path $runtimeRoot 'python\python.exe'
$venv = Join-Path $runtimeRoot 'venv'
& $runtimePython -m venv $venv
if ($LASTEXITCODE -ne 0) { throw 'Patched Python virtual environment creation failed.' }
$python = Join-Path $venv 'Scripts\python.exe'
& $python -c 'import sys; assert sys.version_info[:3] == (3, 12, 16); print(sys.version)'
if ($LASTEXITCODE -ne 0) { throw 'Unexpected Python runtime version.' }
$utf8 = New-Object System.Text.UTF8Encoding($false)
[IO.File]::AppendAllText($env:GITHUB_PATH, (Join-Path $venv 'Scripts') + "`n", $utf8)
[IO.File]::AppendAllText($env:GITHUB_ENV, "pythonLocation=$venv`n", $utf8)
Write-Output "Patched Python archive verified: SHA256 $expected"
