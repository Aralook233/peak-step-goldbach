$ErrorActionPreference = 'Continue'
# Compile LowerWall.lean against PeakReductions and the built mathlib oleans
# of markel-lean (lead's direct-lean recipe; retry on transient
# 'failed to read file').  PeakReductions.lean here is a byte-identical copy
# of F:\GoldBach\hpe_work\prove_c\PeakReductions.lean.
$root = 'F:\GoldBach\hpe_work\knapsack\lean'
$paths = @($root, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$out1 = & $lean -R $root -DautoImplicit=false -DrelaxedAutoImplicit=false -o PeakReductions.olean PeakReductions.lean 2>&1
$rc1 = $LASTEXITCODE
$out2 = & $lean -R $root -DautoImplicit=false -DrelaxedAutoImplicit=false -o LowerWall.olean LowerWall.lean 2>&1
$rc2 = $LASTEXITCODE
Set-Content -Path "$root\compile_rc.txt" -Value "$rc1,$rc2"
$lines = @($out1) + @($out2)
Set-Content -Path "$root\compile_out.txt" -Value $lines
Write-Host "RC(PeakReductions)=$rc1 RC(LowerWall)=$rc2 LINES=$($lines.Count)"
$lines | Select-Object -Last 40
