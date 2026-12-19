@echo off
cd /d "%~dp0"
call config_windows.bat
python tests\run_all.py
pause
