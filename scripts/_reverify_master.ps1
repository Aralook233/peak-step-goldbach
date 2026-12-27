# hpe18v-peaks mechanical verification master driver (v2).
# Recompiles the L-goldbach Lean artifacts and regenerates compile_rc.txt + axioms_out.txt.
$ErrorActionPreference = 'Continue'

$LEAN    = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe'
$LEANLIB = 'C:\Users\German\.elan\toolchains\leanprover--lean4---v4.36.0\lib\lean'
$BASE    = 'F:\GoldBach\markel-lean\.lake\packages'
$PKGS    = @('mathlib','aesop','batteries','Qq','plausible','proofwidgets','importGraph','LeanSearchClient','Cli')

$L5 = 'F:\GoldBach\hpe_work\knapsack\lean5'
$L6 = 'F:\GoldBach\hpe_work\knapsack\lean6'
$L7 = 'F:\GoldBach\hpe_work\knapsack\lean7'
$L2 = 'F:\GoldBach\hpe_work\knapsack\lean2'
$LOGDIR = 'F:\GoldBach\hpe_work\_reverify_logs'

New-Item -ItemType Directory -Force -Path $LOGDIR | Out-Null

function Get-LEANPath([string[]]$roots) {
  $p = @($roots) + @($LEANLIB)
  foreach ($pkg in $PKGS) {
    $c = Join-Path $BASE "$pkg\.lake\build\lib\lean"
    if (Test-Path $c) { $p += $c }
  }
  return ($p -join ';')
}

# Compile one module. Returns rc. Logs full output to $LOGDIR\<tag>.log.
function Invoke-Compile([string]$tag, [string]$root, [string[]]$extraRoots, [string]$leanFile, [string]$olean) {
  $allRoots = @($extraRoots) + @($root)   # deps first, target root LAST (lean requirement)
  $env:LEAN_PATH = Get-LEANPath $allRoots
  $flags = @()
  foreach ($r in $allRoots) { $flags += @('-R', $r) }
  $flags += @('-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
  Set-Location $root
  $rc = -1
  $out = @()
  for ($a = 1; $a -le 3; $a++) {
    $out = & $LEAN @flags -o $olean $leanFile 2>&1
    $rc = $LASTEXITCODE
    if ($rc -eq 0) { break }
    if (@($out -match 'failed to read file').Count -gt 0) { Start-Sleep -Seconds 3; continue }
    break
  }
  @($out) | Set-Content -Path (Join-Path $LOGDIR "$tag.log")
  return $rc
}

# Run an axiom probe (#print axioms). Returns rc + output lines.
function Invoke-Probe([string]$tag, [string]$root, [string[]]$extraRoots, [string]$probeLean) {
  $allRoots = @($extraRoots) + @($root)   # deps first, target root LAST
  $env:LEAN_PATH = Get-LEANPath $allRoots
  $flags = @()
  foreach ($r in $allRoots) { $flags += @('-R', $r) }
  $flags += @('-DautoImplicit=false', '-DrelaxedAutoImplicit=false')
  Set-Location $root
  $out = & $LEAN @flags $probeLean 2>&1
  $rc = $LASTEXITCODE
  @($out) | Set-Content -Path (Join-Path $LOGDIR "$tag.log")
  return @{ rc = $rc; out = @($out) }
}

$summary = New-Object System.Collections.ArrayList

# ================= lean5 (SymV) : probe only (SymV.olean already fresh) =================
$p = Invoke-Probe 'lean5_probe' $L5 @() 'AxiomsProbe.lean'
Set-Content -Path (Join-Path $L5 'axioms_out.txt') -Value $p.out
$al5 = @($p.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("lean5|compile=skip(prebuilt)|probe_rc=$($p.rc)|axioms=$(($al5 -join ' ;; '))")

# ================= lean7 (InR2) : InR2Common + chunks + assembly end-to-end =================
# delete ONLY chunk/assembly/probe artifacts (keep InR2Common.olean prerequisite until recompiled)
Get-ChildItem $L7 -Filter 'InR2Chunk_*.olean' | Remove-Item -Force
Remove-Item (Join-Path $L7 'InR2Assembly.olean') -Force -ErrorAction SilentlyContinue
Remove-Item (Join-Path $L7 'AxiomsProbe.olean') -Force -ErrorAction SilentlyContinue
Get-ChildItem $L7 -Filter '*.olean.log' | Remove-Item -Force -ErrorAction SilentlyContinue

# 1) rebuild InR2Common.olean fresh (prerequisite for all chunks)
$rcCommon = Invoke-Compile 'lean7_InR2Common' $L7 @($L5,$L6) 'InR2Common.lean' 'InR2Common.olean'

$filelist = Get-Content (Join-Path $L7 '_filelist.txt') | Where-Object { $_ -and $_.Trim() -ne '' }
$finalRc7 = 0
if ($rcCommon -ne 0) { $finalRc7 = $rcCommon }
$chunkLog = @("InR2Common RC=$rcCommon")
if ($rcCommon -eq 0) {
  foreach ($f in $filelist) {
    $f = $f.Trim()
    if (-not $f) { continue }
    $oname = [System.IO.Path]::GetFileNameWithoutExtension($f) + '.olean'
    $rc = Invoke-Compile ("lean7_$oname") $L7 @($L5,$L6) $f $oname
    $chunkLog += "RC=$rc $f"
    if ($rc -ne 0) { $finalRc7 = $rc; break }
  }
}
$chunkLog | Set-Content (Join-Path $LOGDIR 'lean7_compile.log')
Set-Content -Path (Join-Path $L7 'compile_rc.txt') -Value "$finalRc7"

$p7 = Invoke-Probe 'lean7_probe' $L7 @($L5,$L6) 'AxiomsProbe.lean'
Set-Content -Path (Join-Path $L7 'axioms_out.txt') -Value $p7.out
$al7 = @($p7.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("lean7|compile_rc=$finalRc7|probe_rc=$($p7.rc)|axioms=$(($al7 -join ' ;; '))")

# ================= logstrip =================
$rc = Invoke-Compile 'logstrip_compile' 'F:\GoldBach\hpe_work\logstrip' @() 'LogStrip.lean' 'LogStrip.olean'
Set-Content -Path 'F:\GoldBach\hpe_work\logstrip\compile_rc.txt' -Value "$rc"
$p = Invoke-Probe 'logstrip_probe' 'F:\GoldBach\hpe_work\logstrip' @() 'AxiomsProbe.lean'
Set-Content -Path 'F:\GoldBach\hpe_work\logstrip\axioms_out.txt' -Value $p.out
$al = @($p.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("logstrip|compile_rc=$rc|probe_rc=$($p.rc)|axioms=$(($al -join ' ;; '))")

# ================= vdeath =================
$rc = Invoke-Compile 'vdeath_compile' 'F:\GoldBach\hpe_work\vdeath' @($L2) 'VDeath.lean' 'VDeath.olean'
Set-Content -Path 'F:\GoldBach\hpe_work\vdeath\compile_rc.txt' -Value "$rc"
$p = Invoke-Probe 'vdeath_probe' 'F:\GoldBach\hpe_work\vdeath' @($L2) 'AxiomsProbe.lean'
Set-Content -Path 'F:\GoldBach\hpe_work\vdeath\axioms_out.txt' -Value $p.out
$al = @($p.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("vdeath|compile_rc=$rc|probe_rc=$($p.rc)|axioms=$(($al -join ' ;; '))")

# ================= h1sharp =================
$rc = Invoke-Compile 'h1sharp_compile' 'F:\GoldBach\hpe_work\h1sharp' @() 'ResidualSharp.lean' 'ResidualSharp.olean'
Set-Content -Path 'F:\GoldBach\hpe_work\h1sharp\compile_rc.txt' -Value "$rc"
$p = Invoke-Probe 'h1sharp_probe' 'F:\GoldBach\hpe_work\h1sharp' @() 'AxiomsProbe.lean'
Set-Content -Path 'F:\GoldBach\hpe_work\h1sharp\axioms_out.txt' -Value $p.out
$al = @($p.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("h1sharp|compile_rc=$rc|probe_rc=$($p.rc)|axioms=$(($al -join ' ;; '))")

# ================= vcert =================
$rc = Invoke-Compile 'vcert_compile' 'F:\GoldBach\hpe_work\vcert' @($L2) 'TieFreeVCert.lean' 'TieFreeVCert.olean'
Set-Content -Path 'F:\GoldBach\hpe_work\vcert\compile_rc.txt' -Value "$rc"
$p = Invoke-Probe 'vcert_probe' 'F:\GoldBach\hpe_work\vcert' @($L2) 'AxiomsProbe.lean'
Set-Content -Path 'F:\GoldBach\hpe_work\vcert\axioms_out.txt' -Value $p.out
$al = @($p.out | Select-String -Pattern 'depends on axioms' | ForEach-Object { $_.Line.Trim() })
[void]$summary.Add("vcert|compile_rc=$rc|probe_rc=$($p.rc)|axioms=$(($al -join ' ;; '))")

# ================= write summary =================
$summary | Set-Content -Path 'F:\GoldBach\hpe_work\_reverify_summary.txt'
Write-Output '===== REVERIFY SUMMARY ====='
$summary | ForEach-Object { Write-Output $_ }
Write-Output '===== END SUMMARY ====='
