$ErrorActionPreference = 'Continue'
# Axiom probe: mvComparison / log_sq_le must depend only on the standard three;
# lowerWall_mv adds exactly the single named input mv_rep_lower.
$root = 'F:\GoldBach\hpe_work\mvbridge'
$depRoot = 'F:\GoldBach\hpe_work\knapsack\lean4'
$paths = @($root, $depRoot, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$out = & 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe' -R $root MVBridgeProbe.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path "$root\axioms_out.txt" -Value $out
Write-Host "RC=$rc"
$out
