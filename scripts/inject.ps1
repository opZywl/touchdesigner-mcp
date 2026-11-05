#Requires -Version 5.1
# Injeta um arquivo .py no TouchDesigner via Textport (clipboard + atalhos).
# SEGURO: confirma foco da janela antes de digitar; se nao conseguir, ABORTA
# (nunca envia teclas as cegas, o que ja derrubou o TD antes).
# Uso: inject.ps1 -Py <caminho.py> [-Log <caminho.log>] [-Port 9981] [-ProcId N]
param(
    [Parameter(Mandatory = $true)][string]$Py,
    [string]$Log = '',
    [int]$Port = 0,
    [int]$ProcId = 0
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class WinFocus {
    [StructLayout(LayoutKind.Sequential)] public struct RECT { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
    [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a, uint b, bool f);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr hWnd, out RECT r);
    [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
    [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint dx, uint dy, uint d, int e);
    [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
    public static void Force(IntPtr hWnd) {
        ShowWindow(hWnd, 9);
        uint pid; uint fg = GetWindowThreadProcessId(GetForegroundWindow(), out pid);
        uint cur = GetCurrentThreadId();
        AttachThreadInput(cur, fg, true);
        BringWindowToTop(hWnd); SetForegroundWindow(hWnd);
        AttachThreadInput(cur, fg, false);
    }
    public static void Click(IntPtr hWnd) {
        RECT r; GetWindowRect(hWnd, out r);
        int x = (r.Left + r.Right) / 2;
        int y = (r.Top + r.Bottom) / 2;
        SetCursorPos(x, y);
        mouse_event(0x0002, 0, 0, 0, 0);
        mouse_event(0x0004, 0, 0, 0, 0);
    }
    public static bool IsForeground(IntPtr hWnd) { return GetForegroundWindow() == hWnd; }
}
"@

$pyFwd = $Py -replace '\\', '/'
$CMD = "exec(open('$pyFwd').read())"

function Test-Port { param([int]$p)
    $tcp = New-Object System.Net.Sockets.TcpClient
    try { $iar = $tcp.BeginConnect('127.0.0.1', $p, $null, $null); return ($iar.AsyncWaitHandle.WaitOne(800) -and $tcp.Connected) }
    catch { return $false } finally { $tcp.Close() }
}
function Focus-Confirm { param($hwnd)
    for ($t = 1; $t -le 4; $t++) {
        [WinFocus]::Force($hwnd); Start-Sleep -Milliseconds 400
        [WinFocus]::Click($hwnd);  Start-Sleep -Milliseconds 500
        if ([WinFocus]::IsForeground($hwnd)) { return $true }
        Write-Host ("   foco tentativa {0}: ainda nao" -f $t) -ForegroundColor DarkYellow
        Start-Sleep -Milliseconds 500
    }
    return $false
}
function Send-Cmd {
    [System.Windows.Forms.SendKeys]::SendWait('%t'); Start-Sleep -Milliseconds 1300
    [System.Windows.Forms.SendKeys]::SendWait('^v'); Start-Sleep -Milliseconds 600
    [System.Windows.Forms.SendKeys]::SendWait('~')
}

if ($Log -and (Test-Path $Log)) { Remove-Item $Log -Force }
if ($ProcId -gt 0) { $proc = Get-Process -Id $ProcId -ErrorAction SilentlyContinue }
else { $proc = Get-Process -Name 'TouchDesigner' -ErrorAction SilentlyContinue | Select-Object -First 1 }
if (-not $proc) { Write-Host '[ERRO] TouchDesigner nao aberto.' -ForegroundColor Red; exit 1 }
$hwnd = $proc.MainWindowHandle
Write-Host ("alvo: PID {0} hwnd {1}" -f $proc.Id, $hwnd) -ForegroundColor Gray
Set-Clipboard -Value $CMD

if (-not (Focus-Confirm $hwnd)) {
    Write-Host '[ABORTADO] Nao consegui focar a janela do TD. NAO enviei teclas (evita crash).' -ForegroundColor Red
    Write-Host '   Dica: clique na janela do TouchDesigner e rode de novo.' -ForegroundColor Yellow
    exit 3
}
Write-Host '   foco confirmado -> enviando comando' -ForegroundColor Green
Send-Cmd

$haveLog = $false
if ($Log) { for ($i = 0; $i -lt 6; $i++) { Start-Sleep -Seconds 1; if (Test-Path $Log) { $haveLog = $true; break } } }
elseif (-not $Log) { Start-Sleep -Seconds 3 }

if ($Log) {
    Write-Host ''
    if (Test-Path $Log) {
        Write-Host '===== LOG =====' -ForegroundColor Yellow
        Get-Content $Log | ForEach-Object { Write-Host "  $_" }
        Write-Host '===============' -ForegroundColor Yellow
    } else { Write-Host '[!] log nao gerado.' -ForegroundColor Yellow }
}
if ($Port -gt 0) {
    $ok = $false
    for ($i = 0; $i -lt 10; $i++) { if (Test-Port $Port) { $ok = $true; break }; Start-Sleep -Seconds 1 }
    if ($ok) { Write-Host ("[OK] porta {0} ABERTA" -f $Port) -ForegroundColor Green }
    else { Write-Host ("[!] porta {0} fechada" -f $Port) -ForegroundColor Yellow }
}
