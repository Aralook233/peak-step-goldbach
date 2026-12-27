$ErrorActionPreference = 'Continue'
# Compile MVSingularSeries.olean (stage 1: elementary singular-series lower bound)
# against the built mathlib oleans of markel-lean (same recipe as mvbridge).
$root = 'F:\GoldBach\hpe_work\mvlean'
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

$files = @('MVSingularSeries.lean', 'MVSingularSeriesInfinite.lean', 'MVSingularSeriesLower.lean')
if ($args.Count -gt 0) { $files = $args }

$allLines = @()
$allRc = @()
foreach ($f in $files) {
  $o = $null
  for ($attempt = 1; $attempt -le 3; $attempt++) {
    $o = & $lean @flags -o ([System.IO.Path]::GetFileNameWithoutExtension($f) + '.olean') $f 2>&1
    $rc = $LASTEXITCODE
    if ($rc -eq 0 -or (@($o -match 'failed to read file').Count -eq 0)) { break }
    Write-Host "retry $f $attempt"
    Start-Sleep -Seconds 3
  }
  $allRc += $rc
  $allLines += @($o)
}
Set-Content -Path "$root\compile_rc.txt" -Value ($allRc -join ',')
Set-Content -Path "$root\compile_out.txt" -Value $allLines
Write-Host "RC=$($allRc -join ',') LINES=$($allLines.Count)"
$allLines | Select-Object -Last 100
