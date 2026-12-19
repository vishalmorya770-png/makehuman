@echo off
cd /d "%~dp0"
call config_windows.bat
set /p NAME=Project ka naam: 
set /p Q=Quality (preview / standard / high) [standard]: 
if "%Q%"=="" set Q=standard
echo Render shuru. Band karke dobara chalao to wahin se aage chalega (resume).
python scripts\pipeline.py render projects\%NAME% --quality %Q% || (echo Render ruk gaya - dobara chalao, resume hoga. & pause & exit /b 1)
python scripts\pipeline.py post projects\%NAME% && python scripts\pipeline.py finish projects\%NAME% && python scripts\pipeline.py qa projects\%NAME%
if errorlevel 1 (echo GALTI. logs dekho. & pause & exit /b 1)
echo HO GAYA: projects\%NAME%\final.mp4 & start "" "projects\%NAME%\final.mp4" & pause
