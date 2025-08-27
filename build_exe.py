#!/usr/bin/env python3
"""
Build Script for Web Scraper Pro v2.0
Creates executable and installer
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def install_requirements():
    """Install required packages for building"""
    print("📦 Installing build requirements...")
    
    requirements = [
        "pyinstaller==6.3.0",
        "auto-py-to-exe==2.36.0",
        "inno-setup==6.2.2"
    ]
    
    for req in requirements:
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", req], check=True)
            print(f"✅ Installed {req}")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {req}")

def create_spec_file():
    """Create PyInstaller spec file"""
    print("📝 Creating PyInstaller spec file...")
    
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('src', 'src'),
        ('config', 'config'),
        ('app.ico', '.'),
        ('requirements.txt', '.'),
        ('README.md', '.'),
    ],
    hiddenimports=[
        'selenium',
        'pandas',
        'openpyxl',
        'webdriver_manager',
        'ttkthemes',
        'PIL',
        'requests',
        'beautifulsoup4',
        'lxml',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'concurrent.futures',
        'threading',
        'logging',
        'json',
        'csv',
        'excel',
        'pathlib',
        'time',
        'gc',
        'typing',
        'urllib',
        'urllib3',
        'certifi',
        'charset_normalizer',
        'idna',
        'requests.adapters',
        'requests.auth',
        'requests.cookies',
        'requests.exceptions',
        'requests.hooks',
        'requests.models',
        'requests.sessions',
        'requests.structures',
        'requests.utils',
        'selenium.common',
        'selenium.webdriver',
        'selenium.webdriver.chrome',
        'selenium.webdriver.chrome.service',
        'selenium.webdriver.chrome.options',
        'selenium.webdriver.common',
        'selenium.webdriver.common.by',
        'selenium.webdriver.common.keys',
        'selenium.webdriver.support',
        'selenium.webdriver.support.ui',
        'selenium.webdriver.support.expected_conditions',
        'webdriver_manager.chrome',
        'pandas.core',
        'pandas.io',
        'pandas.io.excel',
        'openpyxl',
        'openpyxl.workbook',
        'openpyxl.worksheet',
        'openpyxl.styles',
        'openpyxl.utils',
        'ttkthemes',
        'PIL',
        'PIL.Image',
        'PIL.ImageTk',
        'beautifulsoup4',
        'bs4',
        'lxml',
        'lxml.etree',
        'lxml.html',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='WebScraperPro_v2.0',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='app.ico',
    version='version_info.txt',
)
'''
    
    with open('WebScraperPro.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    
    print("✅ Spec file created")

def create_version_info():
    """Create version info file"""
    print("📋 Creating version info...")
    
    version_info = '''VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(2, 0, 0, 0),
    prodvers=(2, 0, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo([
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Web Scraper Pro'),
         StringStruct(u'FileDescription', u'Web Scraper Pro v2.0 - Advanced Web Data Extraction Tool'),
         StringStruct(u'FileVersion', u'2.0.0.0'),
         StringStruct(u'InternalName', u'WebScraperPro'),
         StringStruct(u'LegalCopyright', u'Copyright © 2024 Web Scraper Pro'),
         StringStruct(u'OriginalFilename', u'WebScraperPro_v2.0.exe'),
         StringStruct(u'ProductName', u'Web Scraper Pro'),
         StringStruct(u'ProductVersion', u'2.0.0.0')])
    ]),
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)'''
    
    with open('version_info.txt', 'w', encoding='utf-8') as f:
        f.write(version_info)
    
    print("✅ Version info created")

def build_executable():
    """Build the executable"""
    print("🔨 Building executable...")
    
    try:
        # Build with PyInstaller
        subprocess.run([
            sys.executable, "-m", "PyInstaller",
            "--clean",
            "--noconfirm",
            "WebScraperPro.spec"
        ], check=True)
        
        print("✅ Executable built successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False

def create_installer_script():
    """Create Inno Setup installer script"""
    print("📦 Creating installer script...")
    
    installer_script = '''[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}
AppName=Web Scraper Pro v2.0
AppVersion=2.0.0
AppVerName=Web Scraper Pro v2.0
AppPublisher=Web Scraper Pro
AppPublisherURL=https://github.com/your-repo
AppSupportURL=https://github.com/your-repo/issues
AppUpdatesURL=https://github.com/your-repo/releases
DefaultDirName={autopf}\\Web Scraper Pro v2.0
DefaultGroupName=Web Scraper Pro v2.0
AllowNoIcons=yes
LicenseFile=LICENSE.txt
OutputDir=Webscaper-installer
OutputBaseFilename=WebScraperPro_v2.0_Setup
SetupIconFile=app.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
Source: "dist\\WebScraperPro_v2.0.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "src\\*"; DestDir: "{app}\\src"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "config\\*"; DestDir: "{app}\\config"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "LICENSE.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\\Web Scraper Pro v2.0"; Filename: "{app}\\WebScraperPro_v2.0.exe"
Name: "{group}\\{cm:UninstallProgram,Web Scraper Pro v2.0}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\\Web Scraper Pro v2.0"; Filename: "{app}\\WebScraperPro_v2.0.exe"; Tasks: desktopicon
Name: "{userappdata}\\Microsoft\\Internet Explorer\\Quick Launch\\Web Scraper Pro v2.0"; Filename: "{app}\\WebScraperPro_v2.0.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\\WebScraperPro_v2.0.exe"; Description: "{cm:LaunchProgram,Web Scraper Pro v2.0}"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeSetup(): Boolean;
begin
  Result := True;
end;
'''
    
    with open('installer_script.iss', 'w', encoding='utf-8') as f:
        f.write(installer_script)
    
    print("✅ Installer script created")

def create_license():
    """Create license file"""
    print("📄 Creating license file...")
    
    license_content = '''MIT License

Copyright (c) 2024 Web Scraper Pro

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'''
    
    with open('LICENSE.txt', 'w', encoding='utf-8') as f:
        f.write(license_content)
    
    print("✅ License file created")

def build_installer():
    """Build the installer using Inno Setup"""
    print("🔨 Building installer...")
    
    try:
        # Check if Inno Setup is installed
        inno_compiler = r"C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
        
        if not os.path.exists(inno_compiler):
            print("⚠️  Inno Setup not found. Please install Inno Setup 6 from:")
            print("   https://jrsoftware.org/isinfo.php")
            print("   Then run this script again.")
            return False
        
        # Create installer directory
        os.makedirs('installer', exist_ok=True)
        
        # Build installer
        subprocess.run([
            inno_compiler,
            "installer_script.iss"
        ], check=True)
        
        print("✅ Installer built successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Installer build failed: {e}")
        return False

def main():
    """Main build process"""
    print("🚀 Starting Web Scraper Pro v2.0 Build Process...")
    print("=" * 50)
    
    # Step 1: Install requirements
    install_requirements()
    print()
    
    # Step 2: Create necessary files
    create_spec_file()
    create_version_info()
    create_installer_script()
    create_license()
    print()
    
    # Step 3: Build executable
    if build_executable():
        print()
        
        # Step 4: Build installer
        if build_installer():
            print()
            print("🎉 Build completed successfully!")
            print("📁 Files created:")
            print("   - dist/WebScraperPro_v2.0.exe (Executable)")
            print("   - installer/WebScraperPro_v2.0_Setup.exe (Installer)")
            print()
            print("✅ Ready for distribution!")
        else:
            print("❌ Installer build failed")
    else:
        print("❌ Executable build failed")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
