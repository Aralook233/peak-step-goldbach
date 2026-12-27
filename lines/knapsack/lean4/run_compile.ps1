$ErrorActionPreference = 'Continue'
# Compile PeakReductions.olean + LowerWallSqrt2.olean against the built
# mathlib oleans of markel-lean (lead's direct-lean recipe; retry on
# transient 'failed to read file').  PeakReductions.lean here is a
# byte-identical copy of F:\GoldBach\hpe_work\prove_c\PeakReductions.lean.
$root = 'F:\GoldBach\hpe_work\knapsack\lean4'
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
$out1 = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out1 = & $lean @flags -o PeakReductions.olean PeakReductions.lean 2>&1
  $rc1 = $LASTEXITCODE
  if ($rc1 -eq 0 -or (@($out1 -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry PeakReductions $attempt"
  Start-Sleep -Seconds 3
}
$out2 = $null
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $out2 = & $lean @flags -o LowerWallSqrt2.olean LowerWallSqrt2.lean 2>&1
  $rc2 = $LASTEXITCODE
  if ($rc2 -eq 0 -or (@($out2 -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry LowerWallSqrt2 $attempt"
  Start-Sleep -Seconds 3
}
Set-Content -Path "$root\compile_rc.txt" -Value "$rc1,$rc2"
$lines = @($out1) + @($out2)
Set-Content -Path "$root\compile_out.txt" -Value $lines
Write-Host "RC(PeakReductions)=$rc1 RC(LowerWallSqrt2)=$rc2 LINES=$($lines.Count)"
$lines | Select-Object -Last 60
