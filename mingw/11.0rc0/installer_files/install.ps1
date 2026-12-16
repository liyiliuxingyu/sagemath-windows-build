param([string]$Target)
$ErrorActionPreference = 'SilentlyContinue'
$bat = Join-Path $Target 'sage.bat'
if (-not (Test-Path $bat)) { Write-Host 'ERROR: sage.bat missing after install'; exit 1 }
# Add to user PATH
$userPath = [Environment]::GetEnvironmentVariable('Path','User')
$parts = ($userPath -split ';') | Where-Object { $_ -ne '' }
if ($parts -notcontains $Target) {
  $newPath = (($parts + $Target) -join ';')
  [Environment]::SetEnvironmentVariable('Path', $newPath, 'User')
}
# Start Menu shortcut
$shell = New-Object -ComObject WScript.Shell
$startMenu = Join-Path $env:APPDATA 'Microsoft\Windows\Start Menu\Programs'
$lnk = $shell.CreateShortcut((Join-Path $startMenu 'SageMath 11.0.rc0.lnk'))
$lnk.TargetPath = 'cmd.exe'
$lnk.Arguments = '/k "' + $bat + '"'
$lnk.WorkingDirectory = $Target
$lnk.Description = 'SageMath 11.0.rc0'
$lnk.Save()
# Desktop shortcut
$desktop = [Environment]::GetFolderPath('Desktop')
$lnk2 = $shell.CreateShortcut((Join-Path $desktop 'SageMath 11.0.rc0.lnk'))
$lnk2.TargetPath = 'cmd.exe'
$lnk2.Arguments = '/k "' + $bat + '"'
$lnk2.WorkingDirectory = $Target
$lnk2.Description = 'SageMath 11.0.rc0'
$lnk2.Save()
Write-Host 'Shortcuts created; PATH updated.'
