@echo off
echo 🚀 Fast Starting Web Scraper Pro v2.0...
echo.

REM Set environment variables for faster startup
set PYTHONOPTIMIZE=1
set PYTHONDONTWRITEBYTECODE=1

REM Start the fast startup script
python fast_start.py

REM If there's an error, pause to see the message
if errorlevel 1 (
    echo.
    echo ❌ Error occurred during startup
    pause
)
