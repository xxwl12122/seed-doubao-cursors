# Seed Doubao Cursors 一键安装脚本 (Windows 11 / 10)
# 支持交互式选择，也支持命令行参数：
#   .\Install_Seed_Cursors.ps1 -Theme Cyan|Violet -Size Mini|Standard|Large [-AnimatedNormal] [-NoPrompt]

param(
    [ValidateSet("Cyan", "Violet")]
    [string]$Theme,
    [ValidateSet("Mini", "Standard", "Large")]
    [string]$Size,
    [switch]$AnimatedNormal,
    [switch]$NoPrompt
)

$ErrorActionPreference = "Stop"

if (-not $Theme -and -not $Size -and -not $NoPrompt) {
    Write-Host ""
    Write-Host "=== Seed Doubao Cursors v1.0.0 安装向导 ===" -ForegroundColor Cyan

    Write-Host "第一步：请选择配色主题：" -ForegroundColor Yellow
    Write-Host "  [1] 晴空青紫 Cyan（晴空青蓝渐变 + 豆包圆环 + 四芒星芒，推荐）"
    Write-Host "  [2] 星夜紫霓 Violet（星夜深紫 + 电光青环 + 高对比白光晕）"
    $thChoice = Read-Host "输入数字 (默认 1)"
    switch ($thChoice) {
        "2" { $Theme = "Violet" }
        default { $Theme = "Cyan" }
    }

    Write-Host ""
    Write-Host "第二步：请选择指针尺寸预设：" -ForegroundColor Yellow
    Write-Host "  [1] 迷你 (Mini / 0.68 比例，精致小巧)"
    Write-Host "  [2] 标准 (Standard / 0.78 比例，推荐，贴近原生)"
    Write-Host "  [3] 萌系大号 (Large / 0.95 比例，角色细节更醒目)"
    $szChoice = Read-Host "输入数字 (默认 2)"
    switch ($szChoice) {
        "1" { $Size = "Mini" }
        "3" { $Size = "Large" }
        default { $Size = "Standard" }
    }

    Write-Host ""
    Write-Host "第三步：请选择常规主指针样式：" -ForegroundColor Yellow
    Write-Host "  [1] 动静结合（推荐：主指针静态省资源，加载/后台/链接为动态）"
    Write-Host "  [2] 全动态彩蛋版（主指针每 2.8 秒豆包青蓝圆环与星芒轻轻呼吸）"
    $aniChoice = Read-Host "输入数字 (默认 1)"
    if ($aniChoice -eq "2") {
        $AnimatedNormal = $true
    }
    Write-Host ""
}

if (-not $Theme) { $Theme = "Cyan" }
if (-not $Size) { $Size = "Standard" }

$FolderMap = @{
    "Cyan_Mini"     = "cursors_mini"
    "Cyan_Standard" = "cursors"
    "Cyan_Large"    = "cursors_large"
    "Violet_Mini"     = "cursors_violet_mini"
    "Violet_Standard" = "cursors_violet"
    "Violet_Large"    = "cursors_violet_large"
}

$MapKey = "${Theme}_${Size}"
$SourceDir = Join-Path $PSScriptRoot $FolderMap[$MapKey]
if (-not (Test-Path $SourceDir)) {
    throw "找不到指针目录：$SourceDir`n提示：请先将压缩包完整解压到普通文件夹后再双击 Install.bat！"
}

$InstallDir = Join-Path $env:LOCALAPPDATA "SeedDoubaoCursors"
$SchemeName = "Seed Doubao Cursors"
$ArrowFile = if ($AnimatedNormal) { "01_normal_breathe.ani" } else { "01_normal.cur" }

$CursorMap = [ordered]@{
    "Arrow"       = $ArrowFile
    "Help"        = "02_help.cur"
    "AppStarting" = "03_working.ani"
    "Wait"        = "04_busy.ani"
    "Crosshair"   = "05_precision.cur"
    "IBeam"       = "06_text.cur"
    "NWPen"       = "07_handwriting.cur"
    "No"          = "08_unavailable.cur"
    "SizeNS"      = "09_size_ns.cur"
    "SizeWE"      = "10_size_we.cur"
    "SizeNWSE"    = "11_size_nwse.cur"
    "SizeNESW"    = "12_size_nesw.cur"
    "SizeAll"     = "13_move.cur"
    "UpArrow"     = "14_alternate.cur"
    "Hand"        = "15_link.ani"
    "Pin"         = "16_pin.cur"
    "Person"      = "17_person.cur"
}

$MissingSource = @()
foreach ($entry in $CursorMap.GetEnumerator()) {
    $srcFile = Join-Path $SourceDir $entry.Value
    if (-not (Test-Path $srcFile -PathType Leaf)) {
        $MissingSource += $srcFile
    }
}
if ($MissingSource.Count -gt 0) {
    $list = ($MissingSource -join "`n  - ")
    throw "源目录缺少以下指针文件，已取消安装（未修改系统注册表）：`n  - $list"
}

Write-Host "正在安装 [$Theme / $Size] 预设，复制指针文件到：$InstallDir" -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
Copy-Item -Path (Join-Path $SourceDir "*") -Destination $InstallDir -Force

$MissingTarget = @()
foreach ($entry in $CursorMap.GetEnumerator()) {
    $dstFile = Join-Path $InstallDir $entry.Value
    if (-not (Test-Path $dstFile -PathType Leaf)) {
        $MissingTarget += $dstFile
    }
}
if ($MissingTarget.Count -gt 0) {
    $list = ($MissingTarget -join "`n  - ")
    throw "目标目录文件校验失败，已取消注册表写入：`n  - $list"
}

$CursorKey = "HKCU:\Control Panel\Cursors"
$SchemesKey = "HKCU:\Control Panel\Cursors\Schemes"
$BackupPath = Join-Path $InstallDir "backup_previous_cursors.json"

$CurrentProps = Get-ItemProperty -Path $CursorKey
$CurrentDefault = [string]$CurrentProps.'(default)'
$CurrentArrow = [string]$CurrentProps.Arrow
$IsAlreadyOurs = ($CurrentDefault -eq $SchemeName) -or ($CurrentArrow -like "*SeedDoubaoCursors*")

if ((-not (Test-Path $BackupPath)) -and (-not $IsAlreadyOurs)) {
    $BackupCursors = [ordered]@{}
    foreach ($name in $CursorMap.Keys) {
        $val = $CurrentProps.$name
        $BackupCursors[$name] = if ($null -eq $val) { "" } else { [string]$val }
    }
    $BackupObj = [ordered]@{
        SavedAt      = (Get-Date -Format "o")
        Default      = $CurrentDefault
        SchemeSource = if ($null -eq $CurrentProps.'Scheme Source') { 0 } else { [int]$CurrentProps.'Scheme Source' }
        Cursors      = $BackupCursors
    }
    $BackupObj | ConvertTo-Json -Depth 4 | Set-Content -Path $BackupPath -Encoding UTF8
    Write-Host "已自动备份你原有的鼠标指针方案到：$BackupPath" -ForegroundColor DarkCyan
}

if (-not (Test-Path $SchemesKey)) {
    New-Item -Path $SchemesKey -Force | Out-Null
}
if (Get-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue) {
    Remove-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue
}

$FullPaths = @()
foreach ($entry in $CursorMap.GetEnumerator()) {
    $targetFile = Join-Path $InstallDir $entry.Value
    Set-ItemProperty -Path $CursorKey -Name $entry.Key -Value $targetFile -Type ExpandString
    $FullPaths += $targetFile
}

Set-ItemProperty -Path $SchemesKey -Name $SchemeName -Value ($FullPaths -join ",") -Type ExpandString
Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value $SchemeName
Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value 1 -Type DWord

Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class SeedCursorRefresher {
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool SystemParametersInfoW(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
}
"@

$ok = [SeedCursorRefresher]::SystemParametersInfoW(0x0057, 0, [IntPtr]::Zero, 2)
$modeText = if ($AnimatedNormal) { "全动态呼吸主指针" } else { "动静结合（静态主指针）" }
if ($ok) {
    Write-Host "安装完成！已切换为「$SchemeName」[$Theme / $Size / $modeText]，现在即可体验。" -ForegroundColor Green
} else {
    Write-Warning "注册表已更新，但即时刷新返回 false。可注销重新登录或在「鼠标设置」中点击应用。"
}
