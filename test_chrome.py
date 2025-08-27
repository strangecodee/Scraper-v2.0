#!/usr/bin/env python3
"""
Simple Chrome driver test script
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.core.config_manager import ConfigManager
from src.core.scraper import WebScraper
from src.utils.logger import logger

def test_chrome_setup():
    """Test Chrome driver setup"""
    print("🔧 Testing Chrome driver setup...")
    
    try:
        # Load configuration
        config_manager = ConfigManager()
        config = config_manager.config
        
        print(f"✅ Configuration loaded successfully")
        print(f"   Headless mode: {config.get('headless_mode', False)}")
        print(f"   Max workers: {config.get('max_workers', 3)}")
        print(f"   Timeout: {config.get('timeout', 10)} seconds")
        
        # Test scraper initialization
        print("\n🚀 Testing scraper initialization...")
        scraper = WebScraper(config)
        print("✅ Scraper initialized successfully")
        
        # Test driver setup
        print("\n🌐 Testing Chrome driver setup...")
        driver = scraper._setup_driver()
        print("✅ Chrome driver setup successful!")
        
        # Test a simple page load
        print("\n📄 Testing page load...")
        test_url = "https://www.google.com"
        driver.get(test_url)
        title = driver.title
        print(f"✅ Page loaded successfully! Title: {title}")
        
        # Cleanup
        driver.quit()
        print("\n🎉 All tests passed! Chrome driver is working correctly.")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("1. Make sure Google Chrome is installed and up to date")
        print("2. Try running without headless mode (uncheck 'Headless Mode' in GUI)")
        print("3. Check if your antivirus is blocking Chrome driver")
        print("4. Try running as administrator")
        return False

if __name__ == "__main__":
    success = test_chrome_setup()
    if success:
        print("\n✅ You can now run the main application!")
    else:
        print("\n❌ Please fix the Chrome driver issue before running the main application.")
    
    input("\nPress Enter to exit...")
