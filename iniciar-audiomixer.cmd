@echo off
REM ===========================================================================
REM  Launcher do AudioMixerNew (Hand-Tracked Audio Manipulator) + MCP.
REM  Faz pre-flight, registra o MCP no Claude Code, abre o TouchDesigner com o
REM  .toe (que ja carrega MCP + MediaPipe sozinho) e aguarda o WebServer na
REM  porta 9981. Toda a logica esta no .ps1. Nenhum passo manual.
REM ===========================================================================
setlocal
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\setup-audiomixer.ps1"
endlocal
