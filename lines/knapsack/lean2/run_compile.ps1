$ErrorActionPreference = 'Continue'
# Compile L2Cong.lean against the built mathlib oleans of markel-lean
# (lead's direct-lean recipe; retry on transient 'failed to read file').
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
$flags = @('-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
$out = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out = & $lean @flags -o L2Cong.olean L2Cong.lean 2>&1
  $rc = $LASTEXITCODE
  if ($rc -eq 0 -or (@($out -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry $attempt (transient failed to read file)"
  Start-Sleep -Seconds 3
}
$rc = $LASTEXITCODE
Set-Content -Path "$root\compile_rc.txt" -Value "$rc"
Set-Content -Path "$root\compile_out.txt" -Value (@($out) -join "`n")
Write-Host "RC(L2Cong)=$rc LINES=$(@($out).Count)"
$out | Select-Object -Last 60
