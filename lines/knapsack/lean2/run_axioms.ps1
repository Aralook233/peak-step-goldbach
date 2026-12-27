$ErrorActionPreference = 'Continue'
# Run the axiom probe: every KnapsackL2Cong theorem must depend only on
# [propext, Classical.choice, Quot.sound].
$root = 'F:\GoldBach\hpe_work\knapsack\lean2'
$paths = @($root, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$out = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out = & $lean -R $root L2CongProbe.lean 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($out -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry $attempt (transient failed to read file)"
  Start-Sleep -Seconds 3
}
$rc = $LASTEXITCODE
Set-Content -Path "$root\axioms_out.txt" -Value (@($out) -join "`n")
Write-Host "RC=$rc"
$out
