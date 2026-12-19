@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set HF_HUB_DISABLE_SYMLINKS_WARNING=1
set GRADIO_ANALYTICS_ENABLED=False
set "PY=%USERPROFILE%\reel_voice\venv\Scripts\python.exe"
if not exist "%PY%" (echo Pehle 0_setup_clone.bat chalao. & pause & exit /b 1)
echo Browser mein app khulega. Band karne ke liye ye window band karo.
"%PY%" app.py
pause
