$ErrorActionPreference = 'Continue'
# Compile ONLY MVBridge.lean, reusing the prebuilt PeakReductions.olean /
# LowerWallSqrt2.olean from ..\knapsack\lean4 (same toolchain + mathlib).
$root = 'F:\GoldBach\hpe_work\mvbridge'
$depRoot = 'F:\GoldBach\hpe_work\knapsack\lean4'
$paths = @($root, $depRoot, 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean')
$base = 'F:\GoldBach\markel-lean\.lake\packages'
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$lean = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$flags = @('-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false')

$rc3 = 1
for ($attempt = 1; $attempt -le 3; $attempt++) {
  $o3 = & $lean @flags -o MVBridge.olean MVBridge.lean 2>&1
  $rc3 = $LASTEXITCODE
  if ($rc3 -eq 0 -or (@($o3 -match 'failed to read file').Count -eq 0)) { break }
  Write-Host "retry MVBridge $attempt"
  Start-Sleep -Seconds 3
}
Set-Content -Path "$root\compile_rc.txt" -Value "$rc3"
Set-Content -Path "$root\compile_out.txt" -Value @($o3)
Write-Host "RC(MVBridge)=$rc3 LINES=$(@($o3).Count)"
@($o3) | Select-Object -Last 80
