@echo off
cd /d "%~dp0"
set /p VIDS=Reference MP4 files (space separated, full paths): 
python scripts\studio\reference_analyzer.py docs\reference_analysis\new %VIDS%
echo docs\reference_analysis\new me sheets dekho.
pause
