@echo off
chcp 65001 >nul
cd /d "%~dp0"
python herramientas\actualizar_stats.py
echo.
pause
