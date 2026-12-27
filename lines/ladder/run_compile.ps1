param([string]$LeanFile = 'F:\GoldBach\hpe_work\ladder\Probe1.lean', [string]$OutName = 'compile_out.txt')
$ErrorActionPreference = 'Continue'
$root = 'F:\GoldBach\hpe_work\ladder'
$base = 'F:\GoldBach\markel-lean\.lake\packages'
$paths = @($root)
foreach ($p in @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient')) {
  $c = "$base\$p\.lake\build\lib\lean"
  if (Test-Path $c) { $paths += $c }
}
$env:LEAN_PATH = ($paths -join ';')
Set-Location $root
$name = [System.IO.Path]::GetFileNameWithoutExtension($LeanFile)
$leanArgs = @('-R', $root, '-DautoImplicit=false', '-DrelaxedAutoImplicit=false', '-o', "$name.olean", "$name.lean")
$raw = & lean @leanArgs 2>&1
$rc = $LASTEXITCODE
$lines = @($raw)
Set-Content -Path "F:\GoldBach\hpe_work\ladder\compile_rc.txt" -Value $rc
Set-Content -Path "F:\GoldBach\hpe_work\ladder\$OutName" -Value $lines
Write-Host "RC=$rc LINES=$($lines.Count)"
$lines | Select-Object -Last 80
