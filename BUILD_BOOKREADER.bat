@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title BookReader - build practical works
echo ==========================================
echo   BOOKREADER - BUILD ALL WORKS
echo ==========================================
echo.
where py >nul 2>nul
if errorlevel 1 (
    echo Python 3 was not found. Install Python 3 and run again.
    goto :failed
)
if not exist ".venv\Scripts\python.exe" (
    py -3 -m venv ".venv"
    if errorlevel 1 goto :failed
)
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r "tools\bookreader\requirements.txt"
if errorlevel 1 goto :failed
".venv\Scripts\python.exe" "tools\bookreader\build.py"
if errorlevel 1 goto :failed
echo.
echo Build completed.
explorer "%CD%"
pause
exit /b 0
:failed
echo.
echo Build failed. See the error messages above.
pause
exit /b 1
