@echo off
echo ========================================
echo    Portable Web Scraper GUI Launcher
echo ========================================
echo.
echo Starting Portable Web Scraper GUI...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from python.org
    pause
    exit /b 1
)

REM Check if dependencies are installed
echo Checking dependencies...
pip show selenium >nul 2>&1
if errorlevel 1 (
    echo Installing required dependencies...
    pip install -r requirements.txt
)

REM Launch the GUI application
echo.
echo Launching GUI application...
python scraper_gui.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start the GUI application
    echo Please check if all dependencies are installed
    echo Run: pip install -r requirements.txt
    pause
)

echo.
echo Application closed.
pause
