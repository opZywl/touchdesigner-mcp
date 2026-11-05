#Requires -Version 5.1
# Injeta scripts\boot_mcp.py no TouchDesigner via Textport (clipboard + atalhos)
# e valida o WebServer na porta 9981 lendo o log gerado em disco.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms

Add-Type @"
using System;
using System.Runtime.InteropServices;
public class WinFocus {
    [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
    [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr hWnd);
    [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr hWnd, out uint pid);
    [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a, uint b, bool f);
    [DllImport("kernel32.dll")] public static extern uint GetCurrentThreadId();
    public static void Force(IntPtr hWnd) {
        ShowWindow(hWnd, 9);
        uint pid;
        uint fg = GetWindowThreadProcessId(GetForegroundWindow(), out pid);
        uint cur = GetCurrentThreadId();
        AttachThreadInput(cur, fg, true);
        BringWindowToTop(hWnd);
        SetForegroundWindow(hWnd);
        AttachThreadInput(cur, fg, false);
    }
    public static bool IsForeground(IntPtr hWnd) { return GetForegroundWindow() == hWnd; }
}
"@

$LOG  = 'C:\Users\lucas\WebstormProjects\touchdesigner-mcp\scripts\boot_mcp.log'
$CMD  = "exec(open('C:/Users/lucas/WebstormProjects/touchdesigner-mcp/scripts/boot_mcp.py').read())"
$PORT = 9981

function Test-Port {
    param([int]$p)
    $tcp = New-Object System.Net.Sockets.TcpClient
    try {
        $iar = $tcp.BeginConnect('127.0.0.1', $p, $null, $null)
        return ($iar.AsyncWaitHandle.WaitOne(800) -and $tcp.Connected)
    } catch { return $false } finally { $tcp.Close() }
}

function Send-Boot {
    [System.Windows.Forms.SendKeys]::SendWait('%t')   # Alt+T (toggle Textport)
    Start-Sleep -Milliseconds 1300
    [System.Windows.Forms.SendKeys]::SendWait('^v')   # Ctrl+V
    Start-Sleep -Milliseconds 600
    [System.Windows.Forms.SendKeys]::SendWait('~')    # Enter
}

Write-Host '>> Preparando injecao...' -ForegroundColor Cyan
if (Test-Path $LOG) { Remove-Item $LOG -Force }

$proc = Get-Process -Name 'TouchDesigner' -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $proc) { Write-Host '[ERRO] TouchDesigner nao esta aberto.' -ForegroundColor Red; exit 1 }
$hwnd = $proc.MainWindowHandle
Write-Host ("   TD PID {0} | hwnd {1}" -f $proc.Id, $hwnd) -ForegroundColor Gray

Set-Clipboard -Value $CMD

# tentativa 1
[WinFocus]::Force($hwnd)
Start-Sleep -Milliseconds 700
$fg = [WinFocus]::IsForeground($hwnd)
Write-Host ("   foco TD (tentativa 1): {0}" -f $fg) -ForegroundColor Gray
Send-Boot

$haveLog = $false
for ($i = 0; $i -lt 4; $i++) { Start-Sleep -Seconds 1; if (Test-Path $LOG) { $haveLog = $true; break } }

# tentativa 2 (caso o Textport estivesse aberto e o 1o Alt+T tenha fechado)
if (-not $haveLog) {
    Write-Host '   log ausente -> tentativa 2' -ForegroundColor DarkYellow
    [WinFocus]::Force($hwnd)
    Start-Sleep -Milliseconds 700
    $fg = [WinFocus]::IsForeground($hwnd)
    Write-Host ("   foco TD (tentativa 2): {0}" -f $fg) -ForegroundColor Gray
    Send-Boot
    for ($i = 0; $i -lt 4; $i++) { Start-Sleep -Seconds 1; if (Test-Path $LOG) { $haveLog = $true; break } }
}

Write-Host '>> Aguardando o WebServer subir...' -ForegroundColor Cyan
$ok = $false
for ($i = 0; $i -lt 12; $i++) { if (Test-Port $PORT) { $ok = $true; break }; Start-Sleep -Seconds 1 }

Write-Host ''
if (Test-Path $LOG) {
    Write-Host '===== LOG boot_mcp =====' -ForegroundColor Yellow
    Get-Content $LOG | ForEach-Object { Write-Host "  $_" }
    Write-Host '========================' -ForegroundColor Yellow
} else {
    Write-Host '[!] boot_mcp.log NAO foi gerado (comando nao chegou ao Textport).' -ForegroundColor Yellow
}

Write-Host ''
if ($ok) {
    Write-Host ("[OK] WebServer ONLINE em http://127.0.0.1:{0}" -f $PORT) -ForegroundColor Green
    exit 0
} else {
    Write-Host ("[!] Porta {0} ainda fechada." -f $PORT) -ForegroundColor Yellow
    exit 2
}
