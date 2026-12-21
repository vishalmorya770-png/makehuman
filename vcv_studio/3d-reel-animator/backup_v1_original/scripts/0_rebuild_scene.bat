@echo off
cd /d "%~dp0"
set "BL="
where blender >nul 2>nul && set "BL=blender"
if not defined BL for /d %%D in ("C:\Program Files\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "BL=%%D\blender.exe"
if not defined BL (echo Blender nahi mila. & pause & exit /b 1)
"%BL%" -b -P build_scene.py
echo scene.blend dobara ban gaya. & pause
