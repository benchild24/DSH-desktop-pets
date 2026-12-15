$repo = Split-Path -Parent $PSScriptRoot
$desktop = [Environment]::GetFolderPath('Desktop')
$final = Join-Path $desktop 'DSH 桌宠.lnk'
$lnk = Join-Path $desktop 'DSH-pets-tmp.lnk'
# Remove the old Clawd shortcut if it is still there.
$old = Join-Path $desktop 'Clawd 鲸鱼娘.lnk'
if (Test-Path -LiteralPath $old) { Remove-Item -LiteralPath $old -Force }
$ws = New-Object -ComObject WScript.Shell
$s = $ws.CreateShortcut($lnk)
$s.TargetPath = "$env:SystemRoot\System32\wscript.exe"
$s.Arguments = '"' + (Join-Path $PSScriptRoot 'start-dsh.vbs') + '"'
$s.WorkingDirectory = $repo
$s.IconLocation = (Join-Path $repo 'assets\icon.ico') + ',0'
$s.Description = 'DSH Desktop Pets'
$s.Save()
if (Test-Path -LiteralPath $final) { Remove-Item -LiteralPath $final -Force }
Rename-Item -LiteralPath $lnk -NewName (Split-Path -Leaf $final)
Write-Host "Shortcut created: $final"
