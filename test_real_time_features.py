#!/usr/bin/env python3
"""
Test script to demonstrate real-time monitoring features
"""

import os
import time
import logging
from logging.handlers import RotatingFileHandler

def setup_test_logging():
    """Setup test logging"""
    os.makedirs('logs', exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            RotatingFileHandler('logs/test_real_time.log', maxBytes=1*1024*1024, backupCount=3),
            logging.StreamHandler()
        ]
    )

def simulate_scraping_activity():
    """Simulate scraping activity for testing real-time monitoring"""
    logger = logging.getLogger()
    
    logger.info("=" * 50)
    logger.info("STARTING REAL-TIME MONITORING TEST")
    logger.info("=" * 50)
    
    # Simulate processing multiple URLs
    test_urls = [
        "https://example.com/page1",
        "https://example.com/page2", 
        "https://example.com/page3",
        "https://example.com/page4",
        "https://example.com/page5"
    ]
    
    for i, url in enumerate(test_urls, 1):
        logger.info(f"Processing URL {i}/{len(test_urls)}: {url}")
        
        # Simulate different processing times
        if i % 2 == 0:
            logger.info("Found due amount: $1,234.56")
            time.sleep(1)  # Simulate processing time
        else:
            logger.warning("Timeout occurred - retrying...")
            time.sleep(2)  # Simulate longer processing time
            
        logger.info(f"Completed URL {i}")
    
    logger.info("=" * 50)
    logger.info("TEST COMPLETED SUCCESSFULLY")
    logger.info("=" * 50)

if __name__ == "__main__":
    print("Testing real-time monitoring features...")
    print("This will generate test logs that can be monitored in the GUI")
    print()
    
    setup_test_logging()
    simulate_scraping_activity()
    
    print()
    print("Test completed! Check the GUI Logs tab to see real-time monitoring in action.")
    print("Log file: logs/test_real_time.log")
