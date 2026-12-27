$ErrorActionPreference = 'Continue'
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
$files = Get-Content "$root\_filelist.txt" | Where-Object { $_ -and $_.Trim() -ne '' }
$sw0 = [System.Diagnostics.Stopwatch]::StartNew()
foreach ($f in $files) {
  $f = $f.Trim()
  if (-not $f) { continue }
  $outName = "$([System.IO.Path]::GetFileNameWithoutExtension($f)).olean"
  if (Test-Path $outName) { Write-Host "SKIP $f"; continue }
  $sw = [System.Diagnostics.Stopwatch]::StartNew()
  $rc = -1
  for ($attempt = 1; $attempt -le 3; $attempt++) {
    & $lean @flags -o $outName $f *> "$outName.log" 2>&1
    $rc = $LASTEXITCODE
    if ($rc -eq 0) { break }
    if (Select-String -Path "$outName.log" -Pattern 'failed to read file' -Quiet) {
      Write-Host "  retry(transient) $attempt $f"
      Start-Sleep -Seconds 3
      continue
    }
    break
  }
  $sw.Stop()
  Write-Host "RC=$rc $([math]::Round($sw.Elapsed.TotalSeconds,1))s $f"
  if ($rc -ne 0) {
    Write-Host "--- errors ---"
    Get-Content "$outName.log" -Tail 25 -ErrorAction SilentlyContinue
    break
  }
}
$sw0.Stop()
Write-Host "TOTAL ELAPSED=$([math]::Round($sw0.Elapsed.TotalSeconds,1))s"
