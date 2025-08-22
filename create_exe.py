#!/usr/bin/env python3
"""
Script to create executable (.exe) from the web scraper GUI
Uses PyInstaller to package the application
"""

import os
import subprocess
import sys
import shutil
from pathlib import Path

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✅ PyInstaller is already installed")
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✅ PyInstaller installed successfully")

def create_executable():
    """Create executable using PyInstaller"""
    print("🚀 Creating executable for Simple Web Scraper GUI...")
    
    # Create the PyInstaller command
    cmd = [
        "pyinstaller",
        "--name=WebScraperPro",
        "--onefile",
        "--windowed",
        "--icon=icon.ico",  # Will use default if not available
        "--add-data=requirements.txt;.",
        "--add-data=README.md;.",
        "--hidden-import=pandas",
        "--hidden-import=selenium",
        "--hidden-import=webdriver_manager",
        "--hidden-import=tkinter",
        "--hidden-import=logging",
        "--hidden-import=json",
        "--hidden-import=threading",
        "--hidden-import=datetime",
        "--hidden-import=gc",
        "simple_scraper_gui.py"
    ]
    
    try:
        print("🔨 Running PyInstaller...")
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=".")
        
        if result.returncode == 0:
            print("✅ Executable created successfully!")
            print(f"📁 Executable location: dist/WebScraperPro.exe")
            
            # Copy additional files to dist folder
            dist_dir = Path("dist")
            files_to_copy = ["requirements.txt", "README.md", "GUI_GUIDE.md", "SIMPLE_GUI_FEATURES.md"]
            
            for file in files_to_copy:
                if Path(file).exists():
                    shutil.copy2(file, dist_dir / file)
                    print(f"📄 Copied {file} to dist folder")
            
            print("\n🎉 Deployment package ready!")
            print("📦 Files in dist folder:")
            for item in (dist_dir).iterdir():
                print(f"   - {item.name}")
                
        else:
            print("❌ PyInstaller failed:")
            print(result.stderr)
            
    except Exception as e:
        print(f"❌ Error creating executable: {e}")

def create_deployment_zip():
    """Create a deployment zip file with all necessary files"""
    import zipfile
    from datetime import datetime
    
    print("📦 Creating deployment zip package...")
    
    dist_dir = Path("dist")
    if not dist_dir.exists():
        print("❌ dist directory not found. Run create_exe.py first.")
        return
    
    # Create zip filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    zip_filename = f"WebScraperPro_Deployment_{timestamp}.zip"
    
    try:
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Add executable
            exe_path = dist_dir / "WebScraperPro.exe"
            if exe_path.exists():
                zipf.write(exe_path, exe_path.name)
            
            # Add documentation files
            docs = ["README.md", "GUI_GUIDE.md", "SIMPLE_GUI_FEATURES.md", "requirements.txt"]
            for doc in docs:
                if Path(doc).exists():
                    zipf.write(doc, doc)
            
            # Create installation instructions
            install_instructions = """Web Scraper Pro - Installation Instructions

1. Extract all files from this zip to a folder on your Windows PC
2. Double-click WebScraperPro.exe to run the application
3. No installation required - it's a portable executable!

Requirements:
- Windows 7 or later
- Google Chrome browser installed
- Internet connection for web scraping

Note: The first run may take a few seconds as it sets up ChromeDriver automatically.

For support, refer to the documentation files included.
"""
            
            zipf.writestr("INSTALLATION.txt", install_instructions)
        
        print(f"✅ Deployment package created: {zip_filename}")
        print(f"📦 Size: {Path(zip_filename).stat().st_size / (1024*1024):.1f} MB")
        
    except Exception as e:
        print(f"❌ Error creating zip package: {e}")

def main():
    """Main function"""
    print("=" * 50)
    print("       Web Scraper Pro - EXE Creator")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("simple_scraper_gui.py").exists():
        print("❌ Error: simple_scraper_gui.py not found in current directory")
        print("💡 Run this script from the portable-optimized-scraper folder")
        return
    
    # Install PyInstaller
    install_pyinstaller()
    
    # Create executable
    create_executable()
    
    # Create deployment package
    create_deployment_zip()
    
    print("\n" + "=" * 50)
    print("🎊 Deployment Complete!")
    print("📋 Next steps:")
    print("   1. Test the executable: dist/WebScraperPro.exe")
    print("   2. Share the zip file for deployment on other PCs")
    print("   3. The application is completely portable - no installation needed!")
    print("=" * 50)

if __name__ == "__main__":
    main()
