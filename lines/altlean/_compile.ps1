param([string]$File, [int]$TimeoutSec = 900)
$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\hpe_work\altlean'
$paths = @($root, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$out = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out = & $lean @flags $File 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($out -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry(transient) $File $attempt"
  Start-Sleep -Seconds 3
}
$sw.Stop()
Write-Host "RC=$rc ELAPSED=$([math]::Round($sw.Elapsed.TotalSeconds,1))s FILE=$File"
$out | Select-Object -Last 120
