@echo off
cd /d "%~dp0"
call config_windows.bat
set /p NAME=Project ka naam (english, no spaces): 
set /p TOPIC=Topic (Hindi/English): 
set /p MODE=Mode A=educational B=what-if C=true story: 
set /p DUR=Duration seconds (60-75): 
python scripts\pipeline.py new projects\%NAME% "%TOPIC%" %MODE% %DUR%
echo projects\%NAME%\storyboard.json me saare TODO bharo, phir run_pipeline.bat
pause
