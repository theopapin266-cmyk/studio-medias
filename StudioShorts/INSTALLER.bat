@echo off
REM Double-clique sur ce fichier pour tout installer (sans droits administrateur).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0outils\installer_windows.ps1"
pause
