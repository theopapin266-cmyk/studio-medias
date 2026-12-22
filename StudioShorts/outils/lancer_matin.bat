@echo off
REM Routine du matin : a ajouter dans le Planificateur de taches Windows (aucun droit admin requis pour une tache a toi).
cd /d "%~dp0.."
claude -p "/matin" > "matin\log.txt" 2>&1
