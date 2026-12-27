param([string]$File, [string]$Out, [int]$TimeoutSec = 600)
$ErrorActionPreference = 'Continue'
$root  = 'F:\GoldBach\hpe_work\knapsack\lean7'
$root5 = 'F:\GoldBach\hpe_work\knapsack\lean5'
$root6 = 'F:\GoldBach\hpe_work\knapsack\lean6'
$paths = @($root, $root5, $root6, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $root5, '-R', $root6, '-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$out = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out = & $lean @flags -o $Out $File 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($out -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry $File $attempt"
  Start-Sleep -Seconds 3
}
$sw.Stop()
Write-Host "RC=$rc  ELAPSED=$([math]::Round($sw.Elapsed.TotalSeconds,1))s  FILE=$File"
$out | Select-Object -Last 60
