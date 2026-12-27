$ErrorActionPreference = 'Continue'
# Compile HLwallSqrt2.lean against prebuilt oleans (knapsack\lean4, logstrip,
# mvbridge) + mathlib.  Retry on transient 'failed to read file'.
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

$rc = 1
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $o = & $lean @flags -o HLwallSqrt2.olean HLwallSqrt2.lean 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($o -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry HLwallSqrt2 $attempt"
  Start-Sleep -Seconds 3
}
Set-Content -Path "$root\compile_rc.txt" -Value "$rc"
Set-Content -Path "$root\compile_out.txt" -Value @($o)
Write-Host "RC(HLwallSqrt2)=$rc LINES=$(@($o).Count)"
@($o) | Select-Object -Last 80
