$ErrorActionPreference = 'Continue'
# Compile PeakReductions.lean (lead's recipe).
$paths = @('C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
$out = & 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe' -DautoImplicit=false -DrelaxedAutoImplicit=false F:\GoldBach\hpe_work\prove_c\PeakReductions.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path F:\GoldBach\hpe_work\prove_c\compile_rc.txt -Value $rc
$out | Set-Content -Path F:\GoldBach\hpe_work\prove_c\compile_out.txt
Write-Host "RC=$rc LINES=$($out.Count)"
$out | Select-Object -First 60
