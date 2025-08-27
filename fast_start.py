#!/usr/bin/env python3
"""
Fast Startup Script for Web Scraper Pro v2.0
Optimized for quick application launch
"""

import sys
import os
import tkinter as tk
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def fast_startup():
    """Fast startup with optimizations"""
    print("🚀 Fast Starting Web Scraper Pro v2.0...")
    
    # Import after path setup
    from src.gui.main_window import MainWindow
    from src.utils.logger import logger
    
    try:
        # Create root window with fast startup
        root = tk.Tk()
        
        # Optimize window creation
        root.withdraw()  # Hide window during setup
        
        # Create main window
        app = MainWindow(root)
        
        # Show window
        root.deiconify()
        
        # Focus window
        root.focus_force()
        
        print("✅ Application started successfully!")
        print("📊 Ready to scrape 831 URLs")
        print("⚡ Optimized for fast performance")
        
        # Start main loop
        root.mainloop()
        
    except Exception as e:
        print(f"❌ Error during startup: {e}")
        logger.error(f"Startup error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = fast_startup()
    if not success:
        input("Press Enter to exit...")
