$ErrorActionPreference = 'Continue'
$base = 'F:\GoldBach\markel-lean\.lake\packages'
$paths = @()
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location F:\GoldBach\markel-lean
$out = & lean -DautoImplicit=false -DrelaxedAutoImplicit=false F:\GoldBach\hpe_work\prove_a\PeakReduce.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path F:\GoldBach\hpe_work\prove_a\compile_rc.txt -Value $rc
$out | Set-Content -Path F:\GoldBach\hpe_work\prove_a\compile_out.txt
Write-Host "RC=$rc LINES=$($out.Count)"
$out | Select-Object -Last 30
