#Requires -Version 5.1
# ============================================================================
#  Setup + launcher do projeto AudioMixerNew (Hand-Tracked Audio Manipulator)
#  + TouchDesigner MCP. Roda tudo 100% sem friccao.
#
#  O .toe ja vem com:
#    - mcp_webserver_base EMBUTIDO (serve a porta 9981 sozinho)
#    - MediaPipe via external tox apontando pra:
#        C:\Users\lucas\td-mcp\mediapipe\release\toxes\MediaPipe.tox
#  Portanto NAO precisa arrastar nenhum .tox na mao. So abrir.
# ============================================================================
$ErrorActionPreference = 'Stop'

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
$REPO     = Split-Path -Parent $PSScriptRoot
$PORT     = 9981
$MCPNAME  = 'touchdesigner'
$MP_TOX   = 'C:\Users\lucas\td-mcp\mediapipe\release\toxes\MediaPipe.tox'

# Candidatos pro .toe (primeiro que existir vence). AudioMixerNew.toe eh o nome
# canonico que o TouchDesigner grava ao salvar (ele remove o sufixo .11).
$TOE_CANDIDATES = @(
    'C:\Users\lucas\Downloads\AudioMixerNew.toe',
    'C:\Users\lucas\Downloads\AudioMixerNew.11.toe',
    (Join-Path $REPO 'AudioMixerNew.toe')
)

# ---------------------------------------------------------------------------
# Helpers de UI
# ---------------------------------------------------------------------------
function Ok($m)   { Write-Host "  [OK]   $m" -ForegroundColor Green }
function Bad($m)  { Write-Host "  [ERRO] $m" -ForegroundColor Red }
function Warn($m) { Write-Host "  [!]    $m" -ForegroundColor Yellow }
function Step($m) { Write-Host ""; Write-Host ">> $m" -ForegroundColor Cyan }
function Die($m)  { Bad $m; Write-Host ""; Read-Host 'Pressione ENTER para sair'; exit 1 }

Clear-Host
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "  AudioMixerNew  -  Hand-Tracked Audio Manipulator" -ForegroundColor Magenta
Write-Host "  Setup TouchDesigner + MCP (Claude)" -ForegroundColor Magenta
Write-Host "============================================================" -ForegroundColor Magenta

# ---------------------------------------------------------------------------
# 1. Pre-flight checks
# ---------------------------------------------------------------------------
Step '1/5  Verificando pre-requisitos'

# TouchDesigner.exe
$TD_EXE = $null
$tdRoots = @('C:\Program Files\Derivative','C:\Program Files (x86)\Derivative')
foreach ($root in $tdRoots) {
    if (Test-Path $root) {
        Get-ChildItem $root -Directory -ErrorAction SilentlyContinue |
            Sort-Object Name -Descending |
            ForEach-Object {
                $exe = Join-Path $_.FullName 'bin\TouchDesigner.exe'
                if (-not $TD_EXE -and (Test-Path $exe)) { $TD_EXE = $exe }
            }
    }
}
if ($TD_EXE) { Ok "TouchDesigner: $TD_EXE" } else { Die 'TouchDesigner.exe nao encontrado em C:\Program Files\Derivative\*\bin\.' }

# .toe
$TOE = $null
foreach ($c in $TOE_CANDIDATES) { if (-not $TOE -and (Test-Path $c)) { $TOE = $c } }
if ($TOE) { Ok "Projeto: $TOE" } else { Die "AudioMixerNew.toe nao encontrado em Downloads nem no repo." }

# MediaPipe.tox (dependencia do hand tracking)
if (Test-Path $MP_TOX) {
    Ok "MediaPipe.tox: $MP_TOX"
} else {
    Warn "MediaPipe.tox NAO encontrado em $MP_TOX"
    Warn "O hand tracking nao vai funcionar ate esse arquivo existir nesse caminho."
}

# Node + Claude CLI (so pra parte MCP; opcionais pro app rodar)
try { $nodeVer = (& node --version) } catch { $nodeVer = $null }
if ($nodeVer) { Ok "Node.js $nodeVer" } else { Warn 'Node.js ausente (a parte MCP sera pulada).' }

$claudeOk = $false
try { cmd /c "claude --version" > $null 2>&1; if ($LASTEXITCODE -eq 0) { $claudeOk = $true } } catch {}
if ($claudeOk) { Ok 'Claude Code CLI encontrado' } else { Warn 'Claude Code CLI ausente (a parte MCP sera pulada).' }

# ---------------------------------------------------------------------------
# 2. MCP server no Claude Code (idempotente)
# ---------------------------------------------------------------------------
Step '2/5  Garantindo o MCP server no Claude Code'
if ($claudeOk -and $nodeVer) {
    $mcpInfo = (cmd /c "claude mcp get $MCPNAME" 2>&1 | Out-String)
    if ($mcpInfo -match $MCPNAME -and $mcpInfo -notmatch 'No MCP server') {
        Ok "MCP '$MCPNAME' ja registrado"
    } else {
        Warn "Registrando MCP '$MCPNAME'..."
        cmd /c "claude mcp add -s user $MCPNAME -- npx -y touchdesigner-mcp-server@latest --stdio" 2>&1 | Out-Null
        if ($LASTEXITCODE -eq 0) { Ok "MCP '$MCPNAME' registrado" } else { Warn 'Falha ao registrar o MCP.' }
    }
} else {
    Warn 'Pulei o passo do MCP (Node/Claude CLI ausentes).'
}

# ---------------------------------------------------------------------------
# 3. Abrir o TouchDesigner com o projeto
# ---------------------------------------------------------------------------
Step '3/5  Abrindo o TouchDesigner'
$tdRunning = Get-Process -Name 'TouchDesigner' -ErrorAction SilentlyContinue
if ($tdRunning) {
    Warn 'TouchDesigner ja esta aberto (nao vou abrir outra instancia).'
} else {
    Start-Process -FilePath $TD_EXE -ArgumentList ('"{0}"' -f $TOE)
    Ok 'TouchDesigner iniciado. O .toe carrega o MCP e o MediaPipe sozinho.'
}

# ---------------------------------------------------------------------------
# 4. Esperar o WebServer MCP (porta 9981)
# ---------------------------------------------------------------------------
Step "4/5  Aguardando o WebServer MCP na porta $PORT"
$deadline = (Get-Date).AddMinutes(3)
$connected = $false
while ((Get-Date) -lt $deadline) {
    $tcp = New-Object System.Net.Sockets.TcpClient
    try {
        $iar = $tcp.BeginConnect('127.0.0.1', $PORT, $null, $null)
        if ($iar.AsyncWaitHandle.WaitOne(800) -and $tcp.Connected) { $connected = $true }
    } catch {} finally { $tcp.Close() }
    if ($connected) { break }
    Write-Host "   ... ainda subindo o TouchDesigner" -ForegroundColor DarkGray
    Start-Sleep -Seconds 3
}
if ($connected) { Ok "WebServer respondendo em http://127.0.0.1:$PORT" }
else { Warn "WebServer nao respondeu em 3 min. Veja se o TouchDesigner abriu sem erro." }

# ---------------------------------------------------------------------------
# 5. Resumo final
# ---------------------------------------------------------------------------
Step '5/5  Pronto'
Write-Host ""
Write-Host "  STATUS:" -ForegroundColor White
Write-Host "   - TouchDesigner ............ aberto com $(Split-Path -Leaf $TOE)" -ForegroundColor Gray
if ($connected) {
    Write-Host "   - WebServer MCP (porta $PORT) . ONLINE" -ForegroundColor Green
} else {
    Write-Host "   - WebServer MCP (porta $PORT) . sem resposta" -ForegroundColor Yellow
}
Write-Host "   - MediaPipe (hand tracking) . external tox auto-carregado" -ForegroundColor Gray
Write-Host "   - MCP no Claude Code ....... '$MCPNAME' (reinicie o Claude pra carregar)" -ForegroundColor Gray
Write-Host ""
Write-Host "  COMO USAR O AUDIO MIXER:" -ForegroundColor White
Write-Host "   - O audio (Kanye - Stronger) ja vem carregado e tocando." -ForegroundColor Gray
Write-Host "   - Fique de frente pra webcam (imagem ESPELHADA)." -ForegroundColor Gray
Write-Host "   - Mostre a mao ESQUERDA, depois a DIREITA (inicializa o tracking)." -ForegroundColor Gray
Write-Host "   - Mao esquerda = velocidade | Mao direita = frequencia | altura = volume" -ForegroundColor Gray
Write-Host ""
Write-Host "  PARA PARAR: feche a janela do TouchDesigner." -ForegroundColor White
Write-Host ""
Read-Host 'Pressione ENTER para fechar esta janela'
