$ErrorActionPreference = 'Continue'
# Compile PeakReductions.lean against the built mathlib oleans of markel-lean
# (same recipe as prove_a\run_compile.ps1).
# NOTE: as of this writing `lean` with `import Mathlib` hangs in this
# environment (olean loading issue); this script is provided for when the
# environment recovers.
$base = 'F:\GoldBach\markel-lean\.lake\packages'
$paths = @()
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location F:\GoldBach\markel-lean
$out = & lean -DautoImplicit=false -DrelaxedAutoImplicit=false F:\GoldBach\hpe_work\prove_c\PeakReductions.lean 2>&1
$rc = $LASTEXITCODE
Set-Content -Path F:\GoldBach\hpe_work\prove_c\compile_rc.txt -Value $rc
$out | Set-Content -Path F:\GoldBach\hpe_work\prove_c\compile_out.txt
Write-Host "RC=$rc LINES=$($out.Count)"
$out | Select-Object -Last 30
