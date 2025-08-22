# 🖥️ Portable Web Scraper GUI Guide

## 📋 Overview

The Portable Web Scraper now includes a modern, user-friendly desktop GUI application that makes web scraping accessible to everyone. This guide covers all aspects of the GUI interface.

## 🚀 Getting Started

### Launching the GUI

**Option 1: Direct Launch (Recommended)**
```bash
# Run the GUI directly
python scraper_gui.py

# Or use the batch file (Windows)
run_gui.bat
```

**Option 2: Menu Launcher**
```bash
# Use the menu launcher for options
launch_app.bat
```

### First Time Setup

1. **Run Setup**: If this is your first time, run the setup script:
   ```bash
   python setup_optimized_scraper.py
   ```

2. **Add URLs**: Edit `links.txt` with your target URLs (one per line)

3. **Launch GUI**: Start the application using one of the methods above

## 🎯 GUI Interface Overview

### Main Tab - Primary Controls

#### 📁 File Selection
- **Excel File**: Browse and select your Excel file containing URLs
- **Links File**: Edit or view the links.txt file directly

#### ⚙️ Settings
- **Headless Mode**: Toggle browser visibility (recommended for performance)
- **Max Workers**: Set concurrent processing threads (1-5, default: 2)

#### 📊 Progress Monitoring
- **Progress Bar**: Real-time progress indicator
- **Status Updates**: Live processing feedback
- **Results Display**: Scraping results in real-time

#### 📋 Results Panel
- Live display of processed URLs and results
- Success/failure status for each URL
- Final summary upon completion

### Settings Tab - Configuration

#### General Settings
- Default file paths and preferences
- Worker thread configuration
- Headless mode toggle

#### Chrome Settings
- **Test ChromeDriver**: Verify ChromeDriver installation
- **Download ChromeDriver**: Open download page for manual installation

#### Data Management
- **Open Data Folder**: Access scraping results
- **Open Logs Folder**: View detailed logs
- **Open Screenshots**: Access error screenshots
- **Clear Old Data**: Remove previous scraping data

### Logs Tab - Monitoring

#### Log Viewer
- Real-time log display
- Automatic scrolling to latest entries
- Color-coded log levels

#### Log Management
- **Refresh**: Update log display
- **Clear**: Remove all log files
- **Save**: Export logs to file

## 🎮 Using the GUI

### Step-by-Step Workflow

1. **Prepare Your Data**
   - Add URLs to `links.txt` (one per line)
   - Or prepare Excel file with 'link' column

2. **Configure Settings**
   - Set desired number of workers (1-5)
   - Enable/disable headless mode
   - Verify ChromeDriver is working

3. **Start Scraping**
   - Click "▶️ Start Scraping" button
   - Monitor progress in real-time
   - View results as they complete

4. **Review Results**
   - Check the results panel for completion status
   - Open data folder to access Excel results
   - Review logs for any errors

### Advanced Features

#### Batch Processing
- Processes URLs in batches of 10 for memory efficiency
- Automatic saving after each batch
- Resume capability if interrupted

#### Error Handling
- Automatic screenshots for failed pages
- Detailed error logging
- Graceful recovery from failures

#### Resource Management
- Low memory footprint (2 workers max)
- Automatic garbage collection
- Chrome instance cleanup

## 🛠️ Troubleshooting

### Common Issues

**ChromeDriver Not Found**
- Use "Test ChromeDriver" button to verify
- Click "Download ChromeDriver" for manual installation
- Ensure Chrome browser is installed

**Memory Issues**
- Reduce "Max Workers" to 1
- Enable headless mode
- Clear old data before starting

**Slow Performance**
- Check internet connection
- Reduce batch size (edit code if needed)
- Close other applications

### Log Analysis

Check these log files for debugging:
- `logs/scraper_gui.log` - Main application logs
- `logs/optimized_scraper.log` - Scraping process logs
- Check timestamps and error messages

## 📊 Performance Tips

### For Best Performance
1. ✅ Use headless mode (enabled by default)
2. ✅ Set workers to 2-3 for optimal balance
3. ✅ Ensure stable internet connection
4. ✅ Close other browser instances

### For Low-End PCs
1. ⚡ Set workers to 1
2. ⚡ Enable headless mode
3. ⚡ Clear all old data before starting
4. ⚡ Close other applications

## 🔧 Customization

### Modifying Settings
Edit `settings.json` for persistent configuration:
```json
{
  "links_file": "links.txt",
  "max_workers": 2,
  "headless_mode": true
}
```

### Advanced Configuration
For power users, modify `scraper_gui.py`:
- Change batch sizes
- Modify timeout settings
- Adjust logging levels
- Customize GUI appearance

## 📱 Keyboard Shortcuts

- `Ctrl+Q` - Quit application
- `Ctrl+R` - Reset application
- `Ctrl+S` - Save settings
- `F5` - Refresh logs

## 🆘 Support

### Getting Help
1. Check the logs tab for error details
2. Review screenshots for visual errors
3. Consult this guide for common issues

### Emergency Recovery
If the GUI becomes unresponsive:
1. Close the application
2. Delete `settings.json` if corrupted
3. Restart the application

## 🎉 Success Tips

- Start with a small test set of URLs
- Verify ChromeDriver is working first
- Monitor system resources during first run
- Save settings after successful configuration

---

**Remember**: The GUI is designed for ease of use while maintaining the powerful scraping capabilities of the underlying engine. For advanced usage, you can still use the CLI version (`portable_optimized_scraper.py`).
