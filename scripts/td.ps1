#Requires -Version 5.1
# Helper: executa Python no TouchDesigner via WebServer MCP e imprime o resultado.
# Uso:
#   .\td.ps1 -Script "result = op('/project1').name"
#   .\td.ps1 -File caminho.py
#   .\td.ps1 -Nodes /project1
param(
    [string]$Script = '',
    [string]$File = '',
    [string]$Nodes = '',
    [string]$Host_ = 'http://127.0.0.1:9981',
    [int]$TimeoutSec = 20
)
$ErrorActionPreference = 'Stop'

if ($Nodes) {
    $u = "$Host_/api/nodes?parentPath=$([uri]::EscapeDataString($Nodes))"
    $r = Invoke-RestMethod -Uri $u -Method Get -TimeoutSec $TimeoutSec
    $r | ConvertTo-Json -Depth 8
    return
}

if ($File) { $Script = Get-Content -Raw -Path $File }
if (-not $Script) { Write-Error 'Informe -Script, -File ou -Nodes'; exit 1 }

$body = @{ script = $Script } | ConvertTo-Json -Depth 5
try {
    $r = Invoke-RestMethod -Uri "$Host_/api/td/server/exec" -Method Post -ContentType 'application/json' -Body $body -TimeoutSec $TimeoutSec
    $r | ConvertTo-Json -Depth 12
} catch {
    $code = $null; if ($_.Exception.Response) { $code = [int]$_.Exception.Response.StatusCode }
    Write-Output "EXEC FALHOU (HTTP $code): $($_.Exception.Message)"
}
