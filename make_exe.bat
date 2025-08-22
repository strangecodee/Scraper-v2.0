@echo off
chcp 65001 >nul
echo.
echo ========================================
echo    Web Scraper Pro - EXE Creator
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo 🚀 Creating executable...

REM Run the Python script to create EXE
python create_exe.py

echo.
echo ========================================
echo    EXE Creation Process Complete!
echo ========================================
echo.
pause
