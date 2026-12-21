@echo off
cd /d "%~dp0"
call config_windows.bat
set /p NAME=Project ka naam (projects\ ke andar): 
for %%S in (validate voice build stills) do (python scripts\pipeline.py %%S projects\%NAME% || (echo STEP %%S FAIL. projects\%NAME%\logs dekho. & pause & exit /b 1))
echo. & echo projects\%NAME%\stills_sheet.jpg dekho. Theek hai to render_scenes.bat chalao. & start "" "projects\%NAME%\stills_sheet.jpg" & pause
