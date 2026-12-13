@echo off
setlocal EnableExtensions
cd /d "%~dp0"
title BookReader - PDF builder

echo ==========================================
echo   BookReader - firm style PDF builder
echo ==========================================
echo.

set "PY_LAUNCHER="
where py >nul 2>nul
if not errorlevel 1 set "PY_LAUNCHER=py -3"

if not defined PY_LAUNCHER (
    where python >nul 2>nul
    if not errorlevel 1 set "PY_LAUNCHER=python"
)

if not defined PY_LAUNCHER (
    echo ERROR: Python 3 was not found.
    echo Install Python 3 from https://www.python.org/downloads/
    echo Enable the Python launcher or add Python to PATH, then run this file again.
    goto :failed
)

echo [1/3] Checking Python...
%PY_LAUNCHER% --version
if errorlevel 1 goto :failed

if not exist ".venv\Scripts\python.exe" (
    echo.
    echo [2/3] Creating a local virtual environment...
    %PY_LAUNCHER% -m venv ".venv"
    if errorlevel 1 goto :failed
) else (
    echo.
    echo [2/3] Using existing local virtual environment...
)

echo.
echo Installing build dependencies...
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check -r "requirements.txt"
if errorlevel 1 goto :failed

echo.
echo [3/3] Building PDF and slide previews...
".venv\Scripts\python.exe" "build.py"
if errorlevel 1 goto :failed

echo.
echo ==========================================
echo   BUILD COMPLETED
echo ==========================================
echo PDF and PNG previews were generated in:
echo %CD%
echo.
explorer "%CD%"
pause
exit /b 0

:failed
echo.
echo ==========================================
echo   BUILD FAILED
echo ==========================================
echo Read the error messages above.
echo Check that Python 3 is installed and that this folder contains
echo build.py, requirements.txt and the SVG folder.
echo.
pause
exit /b 1
