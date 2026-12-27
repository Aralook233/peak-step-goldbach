$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\hpe_work\l12lean'
$depRoots = @(
  'F:\GoldBach\hpe_work\knapsack\lean4',
  'F:\GoldBach\hpe_work\logstrip',
  'F:\GoldBach\hpe_work\mvbridge'
)
$paths = @($root) + $depRoots
$paths += 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean'
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$o = & $lean @flags HLwallSqrt2Probe.lean 2>&1
$rc = $LASTEXITCODE
Write-Host "RC(probe)=$rc"
$o
