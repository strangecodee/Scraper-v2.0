@echo off
echo 📦 Creating Web Scraper Pro v2.0 Distribution Package...
echo.

REM Create distribution folder
set "DIST_FOLDER=WebScraperPro_v2.0_Distribution"
if exist "%DIST_FOLDER%" rmdir /s /q "%DIST_FOLDER%"
mkdir "%DIST_FOLDER%"

REM Copy executable
echo 📋 Copying executable...
copy "dist\WebScraperPro_v2.0.exe" "%DIST_FOLDER%\"

REM Create README for users
echo 📝 Creating user instructions...
echo Web Scraper Pro v2.0 - Installation Instructions > "%DIST_FOLDER%\README.txt"
echo ================================================ >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo 🚀 Quick Start: >> "%DIST_FOLDER%\README.txt"
echo 1. Double-click WebScraperPro_v2.0.exe to run >> "%DIST_FOLDER%\README.txt"
echo 2. No installation required - it's a portable application >> "%DIST_FOLDER%\README.txt"
echo 3. Make sure Chrome browser is installed on your computer >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo 📋 Requirements: >> "%DIST_FOLDER%\README.txt"
echo - Windows 10/11 >> "%DIST_FOLDER%\README.txt"
echo - Google Chrome browser >> "%DIST_FOLDER%\README.txt"
echo - Internet connection for web scraping >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo 🔧 How to Use: >> "%DIST_FOLDER%\README.txt"
echo 1. Prepare an Excel file with URLs in the first column >> "%DIST_FOLDER%\README.txt"
echo 2. Open WebScraperPro_v2.0.exe >> "%DIST_FOLDER%\README.txt"
echo 3. Select your Excel file >> "%DIST_FOLDER%\README.txt"
echo 4. Configure scraping settings >> "%DIST_FOLDER%\README.txt"
echo 5. Click "Start Scraping" >> "%DIST_FOLDER%\README.txt"
echo 6. Results will be saved to Excel automatically >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo ⚠️  Important Notes: >> "%DIST_FOLDER%\README.txt"
echo - The application may take a few seconds to start >> "%DIST_FOLDER%\README.txt"
echo - Chrome browser windows will open during scraping >> "%DIST_FOLDER%\README.txt"
echo - Keep the application running until scraping is complete >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo 📞 Support: >> "%DIST_FOLDER%\README.txt"
echo If you encounter any issues, please contact your system administrator. >> "%DIST_FOLDER%\README.txt"
echo. >> "%DIST_FOLDER%\README.txt"
echo 🎉 Enjoy using Web Scraper Pro v2.0! >> "%DIST_FOLDER%\README.txt"

REM Create desktop shortcut script
echo 🔗 Creating desktop shortcut script...
echo @echo off > "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo echo Creating desktop shortcut for Web Scraper Pro v2.0... >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo powershell "$WshShell = New-Object -comObject WScript.Shell" >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo powershell "$Shortcut = $WshShell.CreateShortcut('%%USERPROFILE%%\Desktop\Web Scraper Pro v2.0.lnk')" >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo powershell "$Shortcut.TargetPath = '%%CD%%\WebScraperPro_v2.0.exe'" >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo powershell "$Shortcut.WorkingDirectory = '%%CD%%'" >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo powershell "$Shortcut.Save()" >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo echo Desktop shortcut created successfully! >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"
echo pause >> "%DIST_FOLDER%\Create_Desktop_Shortcut.bat"

REM Create ZIP file
echo 📦 Creating ZIP package...
powershell Compress-Archive -Path "%DIST_FOLDER%\*" -DestinationPath "WebScraperPro_v2.0_Portable.zip" -Force

echo.
echo ✅ Distribution package created successfully!
echo.
echo 📁 Files created:
echo    📦 WebScraperPro_v2.0_Portable.zip (Ready to share)
echo    📁 %DIST_FOLDER%\ (Individual files)
echo.
echo 🚀 Ready for distribution!
echo.
pause

