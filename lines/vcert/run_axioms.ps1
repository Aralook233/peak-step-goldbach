$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\hpe_work\vcert'
$l2root = 'F:\GoldBach\hpe_work\knapsack\lean2'
$paths = @($root, $l2root, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient','Cli')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $l2root, '-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$out = & $lean @flags AxiomsProbe.lean 2>&1
$rc = $LASTEXITCODE
Write-Host "RC=$rc"
$out | Select-String -Pattern 'axioms|tieFreeV|tieTwo' | Select-Object -First 40
