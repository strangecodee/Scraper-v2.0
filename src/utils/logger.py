"""
Advanced logging system for the web scraper application
"""

import logging
import logging.handlers
import os
from pathlib import Path
from datetime import datetime
from typing import Optional


class Logger:
    """Advanced logging system with file rotation and multiple handlers"""
    
    def __init__(self, name: str = "WebScraper", log_dir: str = "logs"):
        self.name = name
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Create logger
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Prevent duplicate handlers
        if not self.logger.handlers:
            self._setup_handlers()
    
    def _setup_handlers(self):
        """Setup logging handlers"""
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        
        # File handler with rotation
        file_handler = logging.handlers.RotatingFileHandler(
            self.log_dir / f"{self.name.lower()}.log",
            maxBytes=5*1024*1024,  # 5MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        
        # Error file handler
        error_handler = logging.handlers.RotatingFileHandler(
            self.log_dir / f"{self.name.lower()}_errors.log",
            maxBytes=2*1024*1024,  # 2MB
            backupCount=3,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        error_handler.setFormatter(error_formatter)
        
        # Add handlers
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
        self.logger.addHandler(error_handler)
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message"""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Log critical message"""
        self.logger.critical(message)
    
    def exception(self, message: str):
        """Log exception with traceback"""
        self.logger.exception(message)
    
    def log_scraping_result(self, url: str, result: str, status: str = "SUCCESS"):
        """Log scraping result with structured format"""
        self.info(f"SCRAPING_RESULT | URL: {url} | Status: {status} | Result: {result}")
    
    def log_performance(self, operation: str, duration: float, details: Optional[str] = None):
        """Log performance metrics"""
        message = f"PERFORMANCE | Operation: {operation} | Duration: {duration:.2f}s"
        if details:
            message += f" | Details: {details}"
        self.info(message)
    
    def get_log_file_path(self) -> str:
        """Get the main log file path"""
        return str(self.log_dir / f"{self.name.lower()}.log")
    
    def get_error_log_file_path(self) -> str:
        """Get the error log file path"""
        return str(self.log_dir / f"{self.name.lower()}_errors.log")
    
    def clear_logs(self):
        """Clear all log files"""
        try:
            for log_file in self.log_dir.glob("*.log"):
                log_file.unlink()
            self.info("All log files cleared")
        except Exception as e:
            self.error(f"Failed to clear logs: {e}")


# Global logger instance
logger = Logger()
