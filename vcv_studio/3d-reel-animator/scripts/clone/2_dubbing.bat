@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
set HF_HUB_DISABLE_SYMLINKS_WARNING=1
set "PY=%USERPROFILE%\reel_voice\venv\Scripts\python.exe"
if not exist "%PY%" (echo Pehle 0_setup_clone.bat chalao. & pause & exit /b 1)
set "SRC=%~1"
if not "%SRC%"=="" goto ask
set "SRC=%USERPROFILE%\reel_voice\script.txt"
if not exist "%SRC%" copy /y script_example.txt "%SRC%" >nul
echo Notepad khul raha hai. Script likho aur Save karo, Ctrl+S.
start "" notepad "%SRC%"
echo Save karne ke baad yahan koi bhi key dabao.
pause >nul
:ask
set "VOICE="
set /p VOICE=Kaunsi awaaz, Enter = vishal : 
if "%VOICE%"=="" set "VOICE=vishal"
echo  1 = shant   2 = normal   3 = josh, reel ke liye   4 = drama
choice /c 1234 /n /m "Andaaz ka number dabao: "
if errorlevel 4 (set "ST=drama") else if errorlevel 3 (set "ST=josh") else if errorlevel 2 (set "ST=normal") else (set "ST=shant")
"%PY%" dub.py "%SRC%" --voice %VOICE% --style %ST%
if errorlevel 1 (echo GALTI. Upar ka message dekho. & pause & exit /b 1)
pause
