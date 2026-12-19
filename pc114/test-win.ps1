$ErrorActionPreference = 'Stop'
$folder = Join-Path $env:GITHUB_WORKSPACE 'source/app/apps/desktop/src-tauri/target/x86_64-pc-windows-msvc/release/bundle/nsis'
$setups = @(Get-ChildItem -LiteralPath $folder -File -Filter '*-setup.exe')
if ($setups.Count -ne 1) { throw 'Expected one Windows installer' }
$setup = $setups[0]
$testedHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $setup.FullName).Hash
$dest = Join-Path $env:RUNNER_TEMP 'HODLmind114'
if (Test-Path -LiteralPath $dest) { throw 'Test install folder in use' }
$proc = Start-Process -FilePath $setup.FullName -ArgumentList "/S /D=$dest" -PassThru
if (!$proc.WaitForExit(120000) -or $proc.ExitCode -ne 0) { throw 'Test install did not complete' }
$binary = @(Get-ChildItem -LiteralPath $dest -File -Filter '*.exe' | Where-Object { $_.Name -notmatch 'uninstall|unins000' })
if ($binary.Count -ne 1) { throw 'Expected one installed application' }
foreach ($file in @($setup, $binary[0])) {
  $sig = Get-AuthenticodeSignature -FilePath $file.FullName
  Write-Host $file.Name $sig.Status (Get-FileHash -Algorithm SHA256 -Path $file.FullName).Hash
}
$p = Start-Process -FilePath $binary[0].FullName -PassThru
try {
  for ($i=0; $i -lt 40; $i++) {
    Start-Sleep -Seconds 1
    $p.Refresh()
    if ($p.HasExited) { throw 'Closed during launch' }
    if ($p.MainWindowHandle -ne 0) { break }
  }
  Start-Sleep -Seconds 10
  $p.Refresh()
  if ($p.HasExited -or $p.MainWindowHandle -eq 0 -or !$p.Responding) { throw 'No responsive HODLmind window' }
  Write-Host 'Windows test install and launch passed on the temporary GitHub runner.'
} finally {
  if (!$p.HasExited) { $null=$p.CloseMainWindow() }
}
Add-Content -LiteralPath $env:GITHUB_ENV -Value "TESTED_SHA256=$testedHash" -Encoding utf8
