@echo off
echo 🚀 Web Scraper Pro v2.0 - Complete Build Process
echo ================================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Step 1: Install required packages
echo 📦 Step 1: Installing build requirements...
pip install pyinstaller==6.3.0
if errorlevel 1 (
    echo ❌ Failed to install PyInstaller
    pause
    exit /b 1
)

echo ✅ PyInstaller installed
echo.

REM Step 2: Clean previous builds
echo 🧹 Step 2: Cleaning previous builds...
if exist "dist" rmdir /s /q "dist"
if exist "build" rmdir /s /q "build"
if exist "*.spec" del "*.spec"
if exist "WebScraperPro_v2.0_Setup.exe" del "WebScraperPro_v2.0_Setup.exe"

echo ✅ Cleaned previous builds
echo.

REM Step 3: Create license file if it doesn't exist
if not exist "LICENSE.txt" (
    echo 📄 Creating license file...
    echo MIT License > LICENSE.txt
    echo. >> LICENSE.txt
    echo Copyright (c) 2024 Web Scraper Pro >> LICENSE.txt
    echo. >> LICENSE.txt
    echo Permission is hereby granted, free of charge, to any person obtaining a copy >> LICENSE.txt
    echo of this software and associated documentation files (the "Software"), to deal >> LICENSE.txt
    echo in the Software without restriction, including without limitation the rights >> LICENSE.txt
    echo to use, copy, modify, merge, publish, distribute, sublicense, and/or sell >> LICENSE.txt
    echo copies of the Software, and to permit persons to whom the Software is >> LICENSE.txt
    echo furnished to do so, subject to the following conditions: >> LICENSE.txt
    echo. >> LICENSE.txt
    echo The above copyright notice and this permission notice shall be included in all >> LICENSE.txt
    echo copies or substantial portions of the Software. >> LICENSE.txt
    echo. >> LICENSE.txt
    echo THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR >> LICENSE.txt
    echo IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, >> LICENSE.txt
    echo FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE >> LICENSE.txt
    echo AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER >> LICENSE.txt
    echo LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, >> LICENSE.txt
    echo OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE >> LICENSE.txt
    echo SOFTWARE. >> LICENSE.txt
    echo ✅ License file created
    echo.
)

REM Step 4: Build executable
echo 🔨 Step 3: Building executable...
echo This may take several minutes...
echo.

pyinstaller --onefile --windowed --icon=app.ico --name="WebScraperPro_v2.0" --add-data "src;src" --add-data "config;config" --add-data "app.ico;." --add-data "requirements.txt;." --add-data "README.md;." --add-data "LICENSE.txt;." --hidden-import selenium --hidden-import pandas --hidden-import openpyxl --hidden-import webdriver_manager --hidden-import ttkthemes --hidden-import PIL --hidden-import requests --hidden-import beautifulsoup4 --hidden-import lxml --hidden-import tkinter --hidden-import tkinter.ttk --hidden-import tkinter.messagebox --hidden-import tkinter.filedialog --hidden-import concurrent.futures --hidden-import threading --hidden-import logging --hidden-import json --hidden-import csv --hidden-import pathlib --hidden-import time --hidden-import gc --hidden-import typing --hidden-import urllib --hidden-import urllib3 --hidden-import certifi --hidden-import charset_normalizer --hidden-import idna --hidden-import requests.adapters --hidden-import requests.auth --hidden-import requests.cookies --hidden-import requests.exceptions --hidden-import requests.hooks --hidden-import requests.models --hidden-import requests.sessions --hidden-import requests.structures --hidden-import requests.utils --hidden-import selenium.common --hidden-import selenium.webdriver --hidden-import selenium.webdriver.chrome --hidden-import selenium.webdriver.chrome.service --hidden-import selenium.webdriver.chrome.options --hidden-import selenium.webdriver.common --hidden-import selenium.webdriver.common.by --hidden-import selenium.webdriver.common.keys --hidden-import selenium.webdriver.support --hidden-import selenium.webdriver.support.ui --hidden-import selenium.webdriver.support.expected_conditions --hidden-import webdriver_manager.chrome --hidden-import pandas.core --hidden-import pandas.io --hidden-import pandas.io.excel --hidden-import openpyxl --hidden-import openpyxl.workbook --hidden-import openpyxl.worksheet --hidden-import openpyxl.styles --hidden-import openpyxl.utils --hidden-import ttkthemes --hidden-import PIL --hidden-import PIL.Image --hidden-import PIL.ImageTk --hidden-import beautifulsoup4 --hidden-import bs4 --hidden-import lxml --hidden-import lxml.etree --hidden-import lxml.html main.py

if errorlevel 1 (
    echo ❌ Executable build failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)

if not exist "dist\WebScraperPro_v2.0.exe" (
    echo ❌ Executable was not created!
    pause
    exit /b 1
)

echo ✅ Executable built successfully!
echo 📁 Location: dist\WebScraperPro_v2.0.exe
echo.

REM Step 5: Check for NSIS (Inno Setup alternative)
echo 🔍 Step 4: Checking for installer tools...

REM Check for NSIS
set "NSIS_PATH="
for %%i in (
    "C:\Program Files\NSIS\makensis.exe"
    "C:\Program Files (x86)\NSIS\makensis.exe"
    "C:\Program Files\NSIS\Unicode\makensis.exe"
    "C:\Program Files (x86)\NSIS\Unicode\makensis.exe"
) do (
    if exist "%%i" (
        set "NSIS_PATH=%%i"
        goto :nsis_found
    )
)

REM Check for Inno Setup
for %%i in (
    "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
    "C:\Program Files\Inno Setup 6\ISCC.exe"
) do (
    if exist "%%i" (
        set "INNO_PATH=%%i"
        goto :inno_found
    )
)

echo ⚠️  No installer tools found (NSIS or Inno Setup)
echo.
echo 📥 To create an installer, please install one of the following:
echo   1. NSIS: https://nsis.sourceforge.io/Download
echo   2. Inno Setup: https://jrsoftware.org/isinfo.php
echo.
echo ✅ Executable is ready: dist\WebScraperPro_v2.0.exe
echo.
pause
exit /b 0

:nsis_found
echo ✅ NSIS found: %NSIS_PATH%
echo.
echo 🔨 Step 5: Building NSIS installer...
"%NSIS_PATH%" installer.nsi
if errorlevel 1 (
    echo ❌ NSIS installer build failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)

if exist "WebScraperPro_v2.0_Setup.exe" (
    echo ✅ NSIS installer built successfully!
    echo 📁 Location: WebScraperPro_v2.0_Setup.exe
    echo.
    goto :success
) else (
    echo ❌ NSIS installer was not created!
    pause
    exit /b 1
)

:inno_found
echo ✅ Inno Setup found: %INNO_PATH%
echo.
echo 🔨 Step 5: Building Inno Setup installer...
echo Creating Inno Setup script...

REM Create Inno Setup script
echo [Setup] > installer_inno.iss
echo AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890} >> installer_inno.iss
echo AppName=Web Scraper Pro v2.0 >> installer_inno.iss
echo AppVersion=2.0.0 >> installer_inno.iss
echo AppVerName=Web Scraper Pro v2.0 >> installer_inno.iss
echo AppPublisher=Web Scraper Pro >> installer_inno.iss
echo DefaultDirName={autopf}\Web Scraper Pro v2.0 >> installer_inno.iss
echo DefaultGroupName=Web Scraper Pro v2.0 >> installer_inno.iss
echo AllowNoIcons=yes >> installer_inno.iss
echo LicenseFile=LICENSE.txt >> installer_inno.iss
echo OutputDir=. >> installer_inno.iss
echo OutputBaseFilename=WebScraperPro_v2.0_Setup >> installer_inno.iss
echo SetupIconFile=app.ico >> installer_inno.iss
echo Compression=lzma >> installer_inno.iss
echo SolidCompression=yes >> installer_inno.iss
echo WizardStyle=modern >> installer_inno.iss
echo PrivilegesRequired=lowest >> installer_inno.iss
echo. >> installer_inno.iss
echo [Languages] >> installer_inno.iss
echo Name: "english"; MessagesFile: "compiler:Default.isl" >> installer_inno.iss
echo. >> installer_inno.iss
echo [Tasks] >> installer_inno.iss
echo Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked >> installer_inno.iss
echo. >> installer_inno.iss
echo [Files] >> installer_inno.iss
echo Source: "dist\WebScraperPro_v2.0.exe"; DestDir: "{app}"; Flags: ignoreversion >> installer_inno.iss
echo Source: "src\*"; DestDir: "{app}\src"; Flags: ignoreversion recursesubdirs createallsubdirs >> installer_inno.iss
echo Source: "config\*"; DestDir: "{app}\config"; Flags: ignoreversion recursesubdirs createallsubdirs >> installer_inno.iss
echo Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion >> installer_inno.iss
echo Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion >> installer_inno.iss
echo Source: "LICENSE.txt"; DestDir: "{app}"; Flags: ignoreversion >> installer_inno.iss
echo Source: "app.ico"; DestDir: "{app}"; Flags: ignoreversion >> installer_inno.iss
echo. >> installer_inno.iss
echo [Icons] >> installer_inno.iss
echo Name: "{group}\Web Scraper Pro v2.0"; Filename: "{app}\WebScraperPro_v2.0.exe" >> installer_inno.iss
echo Name: "{autodesktop}\Web Scraper Pro v2.0"; Filename: "{app}\WebScraperPro_v2.0.exe"; Tasks: desktopicon >> installer_inno.iss
echo. >> installer_inno.iss
echo [Run] >> installer_inno.iss
echo Filename: "{app}\WebScraperPro_v2.0.exe"; Description: "{cm:LaunchProgram,Web Scraper Pro v2.0}"; Flags: nowait postinstall skipifsilent >> installer_inno.iss

"%INNO_PATH%" installer_inno.iss
if errorlevel 1 (
    echo ❌ Inno Setup installer build failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)

if exist "WebScraperPro_v2.0_Setup.exe" (
    echo ✅ Inno Setup installer built successfully!
    echo 📁 Location: WebScraperPro_v2.0_Setup.exe
    echo.
    goto :success
) else (
    echo ❌ Inno Setup installer was not created!
    pause
    exit /b 1
)

:success
echo 🎉 Build completed successfully!
echo.
echo 📁 Files created:
echo    ✅ dist\WebScraperPro_v2.0.exe (Executable)
if exist "WebScraperPro_v2.0_Setup.exe" (
    echo    ✅ WebScraperPro_v2.0_Setup.exe (Installer)
)
echo.
echo 🚀 Ready for distribution!
echo.
echo 💡 Tips:
echo    - Test the executable before distributing
echo    - The installer will create desktop and start menu shortcuts
echo    - Users can uninstall from Control Panel
echo.
pause
