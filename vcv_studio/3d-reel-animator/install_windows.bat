@echo off
cd /d "%~dp0"
echo === VishalCartoonVerse Cinematic Studio v3: one-time install ===
where python >nul 2>nul || (echo Python nahi mila. https://www.python.org se Python 3.11 install karo, "Add to PATH" tick karke. & pause & exit /b 1)
where ffmpeg >nul 2>nul || (echo ffmpeg nahi mila. Command chalao: winget install Gyan.FFmpeg  phir ye file dobara chalao. & pause & exit /b 1)
python -m pip install -r requirements.txt || (echo pip install fail hua. Internet check karo. & pause & exit /b 1)
if not exist "%USERPROFILE%\kokoro" mkdir "%USERPROFILE%\kokoro"
if not exist "%USERPROFILE%\kokoro\kokoro-v1.0.onnx" curl -L -o "%USERPROFILE%\kokoro\kokoro-v1.0.onnx" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
if not exist "%USERPROFILE%\kokoro\voices-v1.0.bin" curl -L -o "%USERPROFILE%\kokoro\voices-v1.0.bin" https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
call config_windows.bat
if not exist "%BLENDER%" (echo Blender nahi mila: %BLENDER%  -- config_windows.bat me sahi path likho. & pause & exit /b 1)
echo. & echo INSTALL HO GAYA. Ab dashboard.bat chalao. & pause
