$ErrorActionPreference = 'Continue'
$paths = @('F:\GoldBach\hpe_work\prove_c', 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
$out = & 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe' F:\GoldBach\hpe_work\prove_c\AxiomsProbe.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path F:\GoldBach\hpe_work\prove_c\axioms_out.txt -Value $out
Write-Host "RC=$rc"
$out
