"""
Configuration management for the web scraper application
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional


class ConfigManager:
    """Manages application configuration and settings"""
    
    def __init__(self, config_file: str = "config/settings.json"):
        self.config_file = Path(config_file)
        self.config_file.parent.mkdir(exist_ok=True)
        self.default_config = {
            "max_workers": 2,  # Reduced from 3 for faster startup
            "headless_mode": False,  # Disabled by default for better compatibility
            "output_file": "Data_",
            "timeout": 8,  # Reduced from 10 for faster processing
            "retry_attempts": 2,  # Reduced from 3 for faster processing
            "debug_mode": False,  # Enable to see detailed extraction info
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "chrome_options": [
                "--no-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--window-size=1024,768",
                "--disable-blink-features=AutomationControlled",
                "--disable-web-security",
                "--allow-running-insecure-content",
                "--disable-features=VizDisplayCompositor",
                "--disable-extensions",  # Added for faster startup
                "--disable-plugins",     # Added for faster startup
                "--disable-images",      # Added for faster startup
                "--disable-javascript",  # Added for faster startup
                "--disable-css",         # Added for faster startup
                "--disable-animations",  # Added for faster startup
                "--start-maximized"      # Added for better window management on Windows
            ],
            "theme": "modern",
            "auto_save": True,
            "log_level": "INFO"
        }
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from file or create default"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    # Merge with defaults for any missing keys
                    return {**self.default_config, **config}
            else:
                return self.default_config.copy()
        except Exception as e:
            print(f"Error loading config: {e}")
            return self.default_config.copy()
    
    def save_config(self) -> bool:
        """Save current configuration to file"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set configuration value"""
        self.config[key] = value
    
    def update(self, updates: Dict[str, Any]) -> None:
        """Update multiple configuration values"""
        self.config.update(updates)
    
    def reset_to_defaults(self) -> None:
        """Reset configuration to default values"""
        self.config = self.default_config.copy()
        self.save_config()
    
    def export_config(self, export_path: str) -> bool:
        """Export configuration to specified path"""
        try:
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error exporting config: {e}")
            return False
