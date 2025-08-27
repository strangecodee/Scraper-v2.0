#!/usr/bin/env python3
"""
Test script to verify data extraction from a single URL
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.core.config_manager import ConfigManager
from src.core.scraper import WebScraper
from src.utils.logger import logger

def test_single_url_extraction():
    """Test data extraction from a single URL"""
    print("🔧 Testing single URL data extraction...")
    
    # Get URL from user
    url = input("Enter URL to test: ").strip()
    if not url:
        print("❌ No URL provided")
        return False
    
    try:
        # Load configuration with debug mode enabled
        config_manager = ConfigManager()
        config = config_manager.config
        config['debug_mode'] = True  # Enable debug mode
        
        print(f"✅ Configuration loaded")
        print(f"   Debug mode: {config.get('debug_mode', False)}")
        print(f"   Headless mode: {config.get('headless_mode', False)}")
        print(f"   Timeout: {config.get('timeout', 10)} seconds")
        
        # Create scraper
        print("\n🚀 Creating scraper...")
        scraper = WebScraper(config)
        print("✅ Scraper created successfully")
        
        # Test extraction
        print(f"\n🌐 Testing extraction from: {url}")
        print("=" * 60)
        
        result = scraper.scrape_single_url(url)
        
        print("\n📊 Extraction Results:")
        print("=" * 60)
        print(f"URL: {result.get('URL', 'N/A')}")
        print(f"Status: {result.get('Status', 'N/A')}")
        print(f"Due Amount: {result.get('Due_Amount', 'N/A')}")
        print(f"Page Title: {result.get('Page_Title', 'N/A')}")
        print(f"Processing Time: {result.get('Processing_Time', 'N/A')}")
        print(f"Error: {result.get('Error', 'None')}")
        
        if result.get('General_Data'):
            print(f"General Data: {result.get('General_Data', 'N/A')}")
        
        print("=" * 60)
        
        if result.get('Status') == 'Success':
            print("✅ Extraction successful!")
            return True
        else:
            print("❌ Extraction failed or no data found")
            return False
            
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_single_url_extraction()
    if success:
        print("\n✅ You can now use the main application with confidence!")
    else:
        print("\n❌ Please check the URL and try again.")
    
    input("\nPress Enter to exit...")
