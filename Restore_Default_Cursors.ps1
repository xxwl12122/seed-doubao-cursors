# Seed Doubao Cursors 一键恢复 / 彻底卸载脚本 (Windows 11 / 10)
param(
    [switch]$ForceWindowsDefault,
    [switch]$CleanUninstall,
    [switch]$NoPrompt
)

$ErrorActionPreference = "Stop"

$CursorKey = "HKCU:\Control Panel\Cursors"
$SchemesKey = "HKCU:\Control Panel\Cursors\Schemes"
$InstallDir = Join-Path $env:LOCALAPPDATA "SeedDoubaoCursors"
$BackupPath = Join-Path $InstallDir "backup_previous_cursors.json"
$SchemeName = "Seed Doubao Cursors"
$CursorNames = @(
    "Arrow", "Help", "AppStarting", "Wait", "Crosshair",
    "IBeam", "NWPen", "No", "SizeNS", "SizeWE",
    "SizeNWSE", "SizeNESW", "SizeAll", "UpArrow", "Hand",
    "Pin", "Person"
)

$HasBackup = (Test-Path $BackupPath -PathType Leaf)
$UseBackup = $false

if (-not $ForceWindowsDefault -and -not $NoPrompt) {
    Write-Host ""
    Write-Host "=== Seed Doubao Cursors 恢复 / 卸载向导 ===" -ForegroundColor Cyan
    if ($HasBackup) {
        Write-Host "检测到你安装前自动备份的原指针方案：" -ForegroundColor Yellow
        Write-Host "  [1] 恢复安装前的原指针方案（推荐）"
        Write-Host "  [2] 重置为 Windows 系统默认指针"
        Write-Host "  [3] 完全卸载（恢复原方案 + 删除本地指针文件与方案记录）"
        $choice = Read-Host "输入数字 (默认 1)"
        if ($choice -eq "1" -or [string]::IsNullOrWhiteSpace($choice)) {
            $UseBackup = $true
        } elseif ($choice -eq "3") {
            $UseBackup = $true
            $CleanUninstall = $true
        }
    } else {
        Write-Host "请选择操作：" -ForegroundColor Yellow
        Write-Host "  [1] 重置为 Windows 系统默认指针（推荐）"
        Write-Host "  [2] 完全卸载（重置默认 + 删除本地指针文件与方案记录）"
        $choice = Read-Host "输入数字 (默认 1)"
        if ($choice -eq "2") {
            $CleanUninstall = $true
        }
    }
    Write-Host ""
} elseif ($HasBackup -and -not $ForceWindowsDefault) {
    $UseBackup = $true
}

if (Get-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue) {
    Remove-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue
}

if ($UseBackup -and $HasBackup) {
    $Backup = Get-Content -Path $BackupPath -Raw -Encoding UTF8 | ConvertFrom-Json
    $MissingRestored = 0
    foreach ($name in $CursorNames) {
        $val = ""
        if ($Backup.Cursors.PSObject.Properties.Name -contains $name) {
            $val = [string]$Backup.Cursors.$name
        }
        if (-not [string]::IsNullOrWhiteSpace($val)) {
            $expanded = [Environment]::ExpandEnvironmentVariables($val)
            if (-not (Test-Path -LiteralPath $expanded -PathType Leaf)) {
                Write-Warning "原方案中的指针文件已不存在，已回退为空：$val ($name)"
                $val = ""
                $MissingRestored++
            }
        }
        Set-ItemProperty -Path $CursorKey -Name $name -Value $val -Type ExpandString
    }
    $defName = if ($null -eq $Backup.Default) { "" } else { [string]$Backup.Default }
    $srcVal = if ($null -eq $Backup.SchemeSource) { 0 } else { [int]$Backup.SchemeSource }
    Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value $defName
    Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value $srcVal -Type DWord
    $ResultMsg = if ($defName) { "已还原安装前的指针方案「$defName」！" } else { "已还原安装前的指针配置！" }
    if ($MissingRestored -gt 0) {
        $ResultMsg += "（有 $MissingRestored 项因原文件缺失已回退为默认）"
    }
} else {
    foreach ($name in $CursorNames) {
        Set-ItemProperty -Path $CursorKey -Name $name -Value "" -Type ExpandString
    }
    Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value ""
    Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value 0 -Type DWord
    $ResultMsg = "已重置为 Windows 默认鼠标指针！"
}

if ($CleanUninstall -and (Test-Path $SchemesKey)) {
    if (Get-ItemProperty -Path $SchemesKey -Name $SchemeName -ErrorAction SilentlyContinue) {
        Remove-ItemProperty -Path $SchemesKey -Name $SchemeName -ErrorAction SilentlyContinue
    }
}

Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class SeedCursorRefresherRestore {
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool SystemParametersInfoW(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
}
"@

$ok = [SeedCursorRefresherRestore]::SystemParametersInfoW(0x0057, 0, [IntPtr]::Zero, 2)

if ($CleanUninstall -and (Test-Path $InstallDir)) {
    Start-Sleep -Milliseconds 300
    try {
        Remove-Item -Path $InstallDir -Recurse -Force -ErrorAction Stop
        $ResultMsg += "`n已同时删除本地指针目录与注册表方案记录。"
    } catch {
        Write-Warning "注册表已还原，但部分文件仍被系统占用，注销重登后可手动删除：$InstallDir"
    }
}

if ($ok) {
    Write-Host $ResultMsg -ForegroundColor Green
} else {
    Write-Warning "注册表已更新，如未生效请重新打开鼠标设置或注销重登。"
}
