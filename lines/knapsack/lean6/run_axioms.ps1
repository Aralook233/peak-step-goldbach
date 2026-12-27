$ErrorActionPreference = 'Continue'
# Run the axiom probe: every KnapsackSymV declaration must depend only on
# [propext, Classical.choice, Quot.sound].
$root = 'F:\GoldBach\hpe_work\knapsack\lean6'
$root5 = 'F:\GoldBach\hpe_work\knapsack\lean5'
$paths = @($root, $root5, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$out = & 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe' -R $root5 -R $root SymVReverseProbe.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path "$root\axioms_out.txt" -Value $out
Write-Host "RC=$rc"
$out
