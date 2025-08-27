#!/usr/bin/env python3
"""
Web Scraper Pro v2.0 - Main Entry Point
Professional web scraping tool with modern GUI
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox
import traceback

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.gui.main_window import MainWindow
from src.utils.logger import logger


def main():
    """Main application entry point"""
    try:
        # Create root window
        root = tk.Tk()
        
        # Create main application
        app = MainWindow(root)
        
        # Set closing protocol
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Center window on screen
        root.update_idletasks()
        width = root.winfo_width()
        height = root.winfo_height()
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f"{width}x{height}+{x}+{y}")
        
        # Start main loop
        logger.info("Starting Web Scraper Pro v2.0")
        root.mainloop()
        
    except Exception as e:
        # Log error
        logger.critical(f"Critical error in main: {e}")
        logger.exception("Full traceback:")
        
        # Show error dialog
        error_message = f"Critical error occurred:\n{str(e)}\n\nPlease check the logs for details."
        try:
            messagebox.showerror("Critical Error", error_message)
        except:
            # If GUI fails, print to console
            print(f"Critical Error: {error_message}")
            print(f"Traceback: {traceback.format_exc()}")
        
        sys.exit(1)


if __name__ == "__main__":
    main()
