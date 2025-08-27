# 🌐 Web Scraper Pro v2.0

A professional, modular web scraping application with a modern GUI built in Python.

## ✨ Features

### 🚀 Core Functionality
- **Multi-threaded scraping** with configurable worker threads
- **Advanced data extraction** with multiple selector strategies
- **Retry mechanism** with configurable attempts
- **Timeout handling** for robust operation
- **Headless browser support** for background processing

### 🎨 Professional GUI
- **Modern theme** with consistent styling
- **Responsive layout** that adapts to window size
- **Professional color scheme** with hover effects
- **Intuitive controls** for easy operation

### 📊 Data Management
- **Real-time results table** with sorting and filtering
- **Search functionality** across all data fields
- **Status-based filtering** (Success, Error, Timeout, Failed)
- **Advanced export options** with multiple Excel sheets
- **Sample file creation** for easy setup

### 🔧 Advanced Features
- **Configuration management** with persistent settings
- **Comprehensive logging** with file rotation
- **Performance monitoring** with detailed metrics
- **Error handling** with user-friendly messages
- **Context menus** and keyboard shortcuts

## 🏗️ Project Structure

```
Scraper-v2.0/
├── src/                          # Source code
│   ├── __init__.py              # Package initialization
│   ├── core/                    # Core functionality
│   │   ├── __init__.py
│   │   ├── scraper.py          # Web scraping engine
│   │   ├── data_processor.py   # Data handling utilities
│   │   └── config_manager.py   # Configuration management
│   ├── gui/                     # User interface
│   │   ├── __init__.py
│   │   ├── main_window.py      # Main application window
│   │   ├── components/          # GUI components
│   │   │   ├── __init__.py
│   │   │   └── results_table.py # Results display table
│   │   └── themes/              # GUI themes
│   │       ├── __init__.py
│   │       └── modern_theme.py  # Modern professional theme
│   └── utils/                    # Utility functions
│       ├── __init__.py
│       ├── logger.py            # Advanced logging system
│       └── helpers.py           # Helper functions
├── data/                         # Data storage directory
├── logs/                         # Log files directory
├── config/                       # Configuration files
│   └── settings.json            # Default settings
├── requirements.txt              # Python dependencies
├── main.py                      # Application entry point
└── README.md                    # This file
```

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- Chrome browser installed
- Internet connection for initial setup

### Setup Steps

1. **Clone or download** the project files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   python main.py
   ```

## 📖 Usage Guide

### 1. Getting Started
- Launch the application
- Click "📋 Create Sample File" to create a template Excel file
- Fill in your URLs in the sample file

### 2. Configuration
- **Input File**: Select your Excel/CSV file containing URLs
- **Output File**: Choose where to save results
- **Settings**: Configure scraping parameters
  - Max Workers: Number of concurrent threads (1-10)
  - Headless Mode: Run browser in background
  - Timeout: Page load timeout in seconds
  - Retry Attempts: Number of retries on failure

### 3. Running Scraping
- Click "🚀 Start Scraping" to begin
- Monitor progress in real-time
- View results in the professional table
- Use search and filters to analyze data

### 4. Exporting Results
- **Basic Export**: Save results to Excel
- **Advanced Export**: Create detailed report with multiple sheets
- **Filtered Export**: Export only filtered/sorted data

## 🎯 Key Improvements in v2.0

### 🔧 Modular Architecture
- **Separation of concerns** with dedicated modules
- **Reusable components** for easy maintenance
- **Clean interfaces** between modules
- **Extensible design** for future enhancements

### 🎨 Professional GUI
- **Modern design language** with consistent styling
- **Responsive layout** that works on different screen sizes
- **Professional color scheme** with proper contrast
- **Interactive elements** with hover effects and animations

### 📊 Advanced Data Display
- **Real-time table updates** during scraping
- **Sortable columns** with visual indicators
- **Advanced filtering** by status and search terms
- **Context menus** for quick actions
- **Keyboard shortcuts** for power users

### 🚀 Performance Optimizations
- **Multi-threading** for concurrent processing
- **Memory management** with proper cleanup
- **Efficient data structures** for large datasets
- **Optimized browser options** for faster scraping

### 📝 Enhanced Logging
- **Structured logging** with multiple levels
- **File rotation** to manage log sizes
- **Performance metrics** for optimization
- **Error tracking** with detailed context

## ⚙️ Configuration

### Settings File
The application uses `config/settings.json` for configuration:

```json
{
  "max_workers": 3,
  "headless_mode": true,
  "timeout": 10,
  "retry_attempts": 3,
  "chrome_options": [...],
  "theme": "modern"
}
```

### Environment Variables
- `LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR)
- `CONFIG_PATH`: Custom configuration file path

## 🐛 Troubleshooting

### Common Issues

1. **Chrome Driver Issues**
   - Ensure Chrome browser is installed
   - Check internet connection for driver download
   - Verify Chrome version compatibility

2. **Memory Issues**
   - Reduce max_workers for large datasets
   - Enable headless mode
   - Close other applications

3. **Timeout Errors**
   - Increase timeout value in settings
   - Check internet connection
   - Verify target websites are accessible

### Log Files
- Check `logs/scraper_gui.log` for application logs
- Check `logs/scraper_gui_errors.log` for error details

## 🔒 Security Features

- **Input validation** for file paths and URLs
- **Safe file operations** with proper error handling
- **Configuration validation** to prevent invalid settings
- **Log sanitization** to prevent sensitive data exposure

## 🚧 Development

### Adding New Features
1. Follow the modular structure
2. Add proper error handling
3. Include comprehensive logging
4. Update documentation

### Testing
- Test with various file formats
- Verify error handling scenarios
- Check performance with large datasets
- Validate export functionality

## 📄 License

This project is created by Anurag Maurya for educational and professional use.

## 🤝 Contributing

Contributions are welcome! Please:
1. Follow the existing code style
2. Add proper documentation
3. Include error handling
4. Test thoroughly

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review log files for errors
3. Verify configuration settings
4. Test with sample data

---

**Web Scraper Pro v2.0** - Professional web scraping made simple and beautiful! 🚀
