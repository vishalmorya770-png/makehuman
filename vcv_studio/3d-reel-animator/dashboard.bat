@echo off
cd /d "%~dp0"
call config_windows.bat
start "" http://localhost:8765
python scripts\dashboard.py
