@echo off
echo 🚀 Building Web Scraper Pro v2.0 Executable...
echo.

REM Install PyInstaller if not already installed
echo 📦 Installing PyInstaller...
pip install pyinstaller==6.3.0

REM Clean previous builds
echo 🧹 Cleaning previous builds...
if exist "dist" rmdir /s /q "dist"
if exist "build" rmdir /s /q "build"
if exist "*.spec" del "*.spec"

REM Build executable
echo 🔨 Building executable...
pyinstaller --onefile --windowed --icon=app.ico --name="WebScraperPro_v2.0" --add-data "src;src" --add-data "config;config" --add-data "app.ico;." --add-data "requirements.txt;." --add-data "README.md;." --hidden-import selenium --hidden-import pandas --hidden-import openpyxl --hidden-import webdriver_manager --hidden-import ttkthemes --hidden-import PIL --hidden-import requests --hidden-import beautifulsoup4 --hidden-import lxml --hidden-import tkinter --hidden-import tkinter.ttk --hidden-import tkinter.messagebox --hidden-import tkinter.filedialog --hidden-import concurrent.futures --hidden-import threading --hidden-import logging --hidden-import json --hidden-import csv --hidden-import pathlib --hidden-import time --hidden-import gc --hidden-import typing --hidden-import urllib --hidden-import urllib3 --hidden-import certifi --hidden-import charset_normalizer --hidden-import idna --hidden-import requests.adapters --hidden-import requests.auth --hidden-import requests.cookies --hidden-import requests.exceptions --hidden-import requests.hooks --hidden-import requests.models --hidden-import requests.sessions --hidden-import requests.structures --hidden-import requests.utils --hidden-import selenium.common --hidden-import selenium.webdriver --hidden-import selenium.webdriver.chrome --hidden-import selenium.webdriver.chrome.service --hidden-import selenium.webdriver.chrome.options --hidden-import selenium.webdriver.common --hidden-import selenium.webdriver.common.by --hidden-import selenium.webdriver.common.keys --hidden-import selenium.webdriver.support --hidden-import selenium.webdriver.support.ui --hidden-import selenium.webdriver.support.expected_conditions --hidden-import webdriver_manager.chrome --hidden-import pandas.core --hidden-import pandas.io --hidden-import pandas.io.excel --hidden-import openpyxl --hidden-import openpyxl.workbook --hidden-import openpyxl.worksheet --hidden-import openpyxl.styles --hidden-import openpyxl.utils --hidden-import ttkthemes --hidden-import PIL --hidden-import PIL.Image --hidden-import PIL.ImageTk --hidden-import beautifulsoup4 --hidden-import bs4 --hidden-import lxml --hidden-import lxml.etree --hidden-import lxml.html main.py

REM Check if build was successful
if exist "dist\WebScraperPro_v2.0.exe" (
    echo.
    echo ✅ Build completed successfully!
    echo 📁 Executable created: dist\WebScraperPro_v2.0.exe
    echo.
    echo 🎉 Ready to use!
) else (
    echo.
    echo ❌ Build failed!
    echo Please check the error messages above.
)

echo.
pause
