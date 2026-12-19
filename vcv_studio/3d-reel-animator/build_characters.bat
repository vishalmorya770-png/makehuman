@echo off
cd /d "%~dp0"
call config_windows.bat
if "%MH_DATA%"=="" (echo MakeHuman data folder chahiye: set MH_DATA=...\makehuman\data  [sirf naya character banane ke liye; tayaar .blend files assets\characters me hain] & pause & exit /b 1)
for %%C in (config\characters\*.json) do "%BLENDER%" -b --factory-startup -P scripts\aman_real_build\build_character.py -- %%C assets\characters\%%~nC.blend
pause
