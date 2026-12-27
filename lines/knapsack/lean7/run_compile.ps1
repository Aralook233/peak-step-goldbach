$ErrorActionPreference = 'Continue'
# Compile InR2Full.lean (full-range InR2) against SymV (lean5) + SymVReverse (lean6) + mathlib.
$root  = 'F:\GoldBach\hpe_work\knapsack\lean7'
$root5 = 'F:\GoldBach\hpe_work\knapsack\lean5'
$root6 = 'F:\GoldBach\hpe_work\knapsack\lean6'
$paths = @($root, $root5, $root6, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $root5, '-R', $root6, '-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$out = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out = & $lean @flags -o InR2Full.olean InR2Full.lean 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($out -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry InR2Full $attempt"
  Start-Sleep -Seconds 3
}
Set-Content -Path "$root\compile_rc.txt" -Value "$rc"
$lines = @($out)
Set-Content -Path "$root\compile_out.txt" -Value $lines
Write-Host "RC(InR2Full)=$rc LINES=$($lines.Count)"
$lines | Select-Object -Last 120
