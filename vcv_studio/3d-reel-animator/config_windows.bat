@echo off
rem ---- yahan apne PC ke paths likho ----
if "%BLENDER%"=="" set "BLENDER=C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
if "%KOKORO_DIR%"=="" set "KOKORO_DIR=%USERPROFILE%\kokoro"
rem EEVEE on Intel UHD is the default engine. For Cycles CPU set: set VCV_ENGINE=CYCLES
set PYTHONUTF8=1
