@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set "PY=%USERPROFILE%\reel_voice\venv\Scripts\python.exe"
if not exist "%PY%" (echo Pehle 0_setup_clone.bat chalao. & pause & exit /b 1)
if "%~1"=="" (echo Apni recording ki file ko is .bat file par khinch kar chhodo, m4a, mp3 ya wav. & pause & exit /b 1)
set "NAME="
set /p NAME=Awaaz ka naam English mein, Enter = vishal : 
if "%NAME%"=="" set "NAME=vishal"
"%PY%" prep_ref.py "%~1" %NAME%
if errorlevel 1 (echo GALTI. Upar ka message dekho. & pause & exit /b 1)
echo.
echo Chune gaye 3 hisse ab baj rahe hain. Pehla hissa main awaaz hai.
start "" "%~dp0..\..\voice_bank\clone\%NAME%\refs_preview.wav"
pause
