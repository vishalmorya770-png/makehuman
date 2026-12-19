@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ===== Awaaz clone setup: ek hi baar chalana hai (15-40 minute, internet chahiye) =====
set "VENV=%USERPROFILE%\reel_voice\venv"
set "PY=%VENV%\Scripts\python.exe"
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
where uv >nul 2>nul
if errorlevel 1 goto getuv
goto haveuv
:getuv
echo uv install ho raha hai, ye Python khud le aata hai...
powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://astral.sh/uv/install.ps1 | iex"
where uv >nul 2>nul
if errorlevel 1 (echo uv nahi mila. Window band karke ye file dobara chalao. & pause & exit /b 1)
:haveuv
where ffmpeg >nul 2>nul
if errorlevel 1 echo DHYAN: ffmpeg nahi mila. Command Prompt mein chalao: winget install Gyan.FFmpeg
uv venv --python 3.11 "%VENV%"
if errorlevel 1 (echo GALTI: Python 3.11 nahi bana. & pause & exit /b 1)
nvidia-smi >nul 2>nul
if errorlevel 1 goto cpu
echo NVIDIA graphics card mila: GPU wala torch aa raha hai, ~2.5 GB
uv pip install --python "%PY%" torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
goto rest
:cpu
echo NVIDIA card nahi mila: CPU wala torch aa raha hai. Awaaz banegi, par dheere.
uv pip install --python "%PY%" torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu
:rest
if errorlevel 1 (echo GALTI: torch install nahi hua. & pause & exit /b 1)
uv pip install --python "%PY%" chatterbox-tts==0.1.7 soundfile
if errorlevel 1 (echo GALTI: chatterbox install nahi hua. & pause & exit /b 1)
set HF_HUB_DISABLE_SYMLINKS_WARNING=1
set GRADIO_ANALYTICS_ENABLED=False
echo Model download ho raha hai, ~3 GB, sirf pehli baar...
"%PY%" -c "from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M; M.from_pretrained('cpu'); print('MODEL TAIYAR')"
if errorlevel 1 (echo GALTI: model download nahi hua. Internet dekho aur dobara chalao. & pause & exit /b 1)
if not exist "%USERPROFILE%\reel_voice\script.txt" copy /y script_example.txt "%USERPROFILE%\reel_voice\script.txt" >nul
echo.
echo SETUP HO GAYA. Ab 2_dubbing.bat ya 3_tts_app.bat chalao.
pause
