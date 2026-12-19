@echo off
cd /d "%~dp0"
set "BL="
where blender >nul 2>nul && set "BL=blender"
if not defined BL for /d %%D in ("C:\Program Files\Blender Foundation\Blender*") do if exist "%%D\blender.exe" set "BL=%%D\blender.exe"
if not defined BL (echo Blender nahi mila. README_HINDI.txt ka Step 1 dekho. & pause & exit /b 1)
echo Blender: %BL%
if not exist scene.blend (echo scene.blend bana raha hoon... & "%BL%" -b -P build_scene.py)
echo.
echo  1 = Jaldi preview (aadha size, kam quality)
echo  2 = Final (1080x1920, poori quality, graphics card se)
echo  3 = Final, EEVEE engine (bahut tez, thoda kam real)
choice /c 123 /n /m "Number dabao (1/2/3): "
if errorlevel 3 (set "ARGS=--quality final --engine eevee") else if errorlevel 2 (set "ARGS=--quality final --engine cycles") else (set "ARGS=--quality preview --engine cycles")
"%BL%" -b scene.blend -P render.py -- %ARGS%
if errorlevel 1 (echo. & echo GALTI: render ruk gaya. README dekho. & pause & exit /b 1)
echo. & echo Render ho gaya. Ab 2_finish.bat chalao. & pause
