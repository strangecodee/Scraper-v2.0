#!/usr/bin/env python3
"""
Portable Web Scraper Desktop Application
Modern GUI interface for the optimized web scraper.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import threading
import time
import logging
import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from logging.handlers import RotatingFileHandler
import webbrowser
import gc
import json

class ScraperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Portable Web Scraper")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f5f5f5')
        
        # Configure styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.configure_styles()
        
        # Initialize variables
        self.excel_file = tk.StringVar()
        self.max_workers = tk.IntVar(value=2)
        self.headless_mode = tk.BooleanVar(value=True)
        self.scraping_active = False
        self.current_progress = 0
        self.total_urls = 0
        
        # Setup logging
        self.setup_logging()
        
        # Create GUI
        self.create_widgets()
        
        # Load settings
        self.load_settings()
        
    def configure_styles(self):
        """Configure professional styles for the GUI"""
        # Professional color scheme
        self.style.configure('TFrame', background='#f5f5f5')
        self.style.configure('TLabel', background='#f5f5f5', foreground='#333333', font=('Segoe UI', 9))
        self.style.configure('TButton', font=('Segoe UI', 9), padding=5)
        self.style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'), foreground='#007acc')
        self.style.configure('Success.TLabel', foreground='#107c10')
        self.style.configure('Error.TLabel', foreground='#d13438')
        self.style.configure('TNotebook', background='#f5f5f5')
        self.style.configure('TNotebook.Tab', background='#e1e1e1', foreground='#333333', font=('Segoe UI', 9))
        self.style.map('TNotebook.Tab', background=[('selected', '#ffffff')])
        
        # Configure progress bar with professional style
        self.style.configure('Horizontal.TProgressbar', background='#007acc', troughcolor='#e1e1e1')
        
    def setup_logging(self):
        """Setup logging configuration"""
        os.makedirs('logs', exist_ok=True)
        os.makedirs('screenshots', exist_ok=True)
        os.makedirs('data', exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                RotatingFileHandler('logs/scraper_gui.log', maxBytes=5*1024*1024, backupCount=3),
                logging.StreamHandler()
            ]
        )
        
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Header
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, columnspan=3, pady=(0, 20), sticky=(tk.W, tk.E))
        
        header_label = ttk.Label(header_frame, text="🚀 Portable Web Scraper", style='Header.TLabel')
        header_label.pack(side=tk.LEFT)
        
        version_label = ttk.Label(header_frame, text="v1.0 - Optimized for Low Resources", foreground='#95a5a6')
        version_label.pack(side=tk.RIGHT)
        
        # Notebook for tabs
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Main tab
        main_tab = ttk.Frame(notebook, padding="10")
        notebook.add(main_tab, text="Main")
        
        # Settings tab
        settings_tab = ttk.Frame(notebook, padding="10")
        notebook.add(settings_tab, text="Settings")
        
        # Logs tab
        logs_tab = ttk.Frame(notebook, padding="10")
        notebook.add(logs_tab, text="Logs")
        
        # Configure tabs
        main_tab.columnconfigure(1, weight=1)
        settings_tab.columnconfigure(1, weight=1)
        logs_tab.columnconfigure(0, weight=1)
        logs_tab.rowconfigure(0, weight=1)
        
        # Create tab content
        self.create_main_tab(main_tab)
        self.create_settings_tab(settings_tab)
        self.create_logs_tab(logs_tab)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Start auto-refresh for real-time monitoring
        self.auto_refresh_logs()
        
    def create_main_tab(self, parent):
        """Create main tab content"""
        # File selection
        file_frame = ttk.LabelFrame(parent, text="📁 File Selection", padding="10")
        file_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        file_frame.columnconfigure(1, weight=1)
        
        ttk.Label(file_frame, text="Excel File:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(file_frame, textvariable=self.excel_file, width=50).grid(row=0, column=1, padx=5, pady=5, sticky=(tk.W, tk.E))
        ttk.Button(file_frame, text="Browse", command=self.browse_excel).grid(row=0, column=2, padx=5, pady=5)
        
        # Settings
        settings_frame = ttk.LabelFrame(parent, text="⚙️ Settings", padding="10")
        settings_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Checkbutton(settings_frame, text="Headless Mode", variable=self.headless_mode).grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Label(settings_frame, text="Max Workers:").grid(row=0, column=1, sticky=tk.W, padx=20, pady=5)
        ttk.Spinbox(settings_frame, from_=1, to=5, textvariable=self.max_workers, width=5).grid(row=0, column=2, padx=5, pady=5)
        
        # Progress
        progress_frame = ttk.LabelFrame(parent, text="📊 Progress", padding="10")
        progress_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.progress_var = tk.DoubleVar()
        progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100, style='Horizontal.TProgressbar')
        progress_bar.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.progress_label = ttk.Label(progress_frame, text="0% - Waiting to start...")
        self.progress_label.grid(row=1, column=0, columnspan=2, pady=5)
        
        # Results
        results_frame = ttk.LabelFrame(parent, text="📋 Results", padding="10")
        results_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=8, width=70)
        self.results_text.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        self.results_text.config(state=tk.DISABLED)
        
        # Buttons
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        self.start_button = ttk.Button(button_frame, text="▶️ Start Scraping", command=self.start_scraping, width=15)
        self.start_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="🔄 Reset", command=self.reset).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="💾 Save Settings", command=self.save_settings).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="❌ Exit", command=self.root.quit).pack(side=tk.LEFT, padx=5)
        
    def create_settings_tab(self, parent):
        """Create settings tab content"""
        # General settings
        general_frame = ttk.LabelFrame(parent, text="General Settings", padding="10")
        general_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=10)
        general_frame.columnconfigure(1, weight=1)
        
        ttk.Label(general_frame, text="Max Workers (1-5):").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Spinbox(general_frame, from_=1, to=5, textvariable=self.max_workers, width=5).grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
        
        ttk.Checkbutton(general_frame, text="Headless Mode", variable=self.headless_mode).grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # Chrome settings
        chrome_frame = ttk.LabelFrame(parent, text="Chrome Settings", padding="10")
        chrome_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Button(chrome_frame, text="Test ChromeDriver", command=self.test_chromedriver).pack(pady=5)
        ttk.Button(chrome_frame, text="Download ChromeDriver", command=self.download_chromedriver).pack(pady=5)
        
        # Data management
        data_frame = ttk.LabelFrame(parent, text="Data Management", padding="10")
        data_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Button(data_frame, text="Open Data Folder", command=self.open_data_folder).pack(pady=2)
        ttk.Button(data_frame, text="Open Logs Folder", command=self.open_logs_folder).pack(pady=2)
        ttk.Button(data_frame, text="Open Screenshots", command=self.open_screenshots).pack(pady=2)
        ttk.Button(data_frame, text="Clear Old Data", command=self.clear_old_data).pack(pady=2)
        
    def create_logs_tab(self, parent):
        """Create logs tab content"""
        self.log_text = scrolledtext.ScrolledText(parent, height=20, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.log_text.config(state=tk.DISABLED)
        
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=1, column=0, pady=10)
        
        ttk.Button(button_frame, text="Refresh Logs", command=self.refresh_logs).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear Logs", command=self.clear_logs).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Save Logs", command=self.save_logs).pack(side=tk.LEFT, padx=5)
        
    def browse_excel(self):
        """Browse for Excel file"""
        filename = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel files", "*.xlsx;*.xls"), ("All files", "*.*")]
        )
        if filename:
            self.excel_file.set(filename)
            
    def test_chromedriver(self):
        """Test ChromeDriver installation"""
        try:
            driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
            driver.quit()
            messagebox.showinfo("Success", "ChromeDriver is working correctly!")
        except Exception as e:
            messagebox.showerror("Error", f"ChromeDriver test failed:\n{str(e)}")
            
    def download_chromedriver(self):
        """Open ChromeDriver download page"""
        webbrowser.open("https://chromedriver.chromium.org/")
        
    def open_data_folder(self):
        """Open data folder"""
        os.startfile('data')
        
    def open_logs_folder(self):
        """Open logs folder"""
        os.startfile('logs')
        
    def open_screenshots(self):
        """Open screenshots folder"""
        os.startfile('screenshots')
        
    def clear_old_data(self):
        """Clear old data with confirmation"""
        if messagebox.askyesno("Confirm", "Clear all old data (logs, screenshots, data)?"):
            try:
                for folder in ['logs', 'screenshots', 'data']:
                    for file in os.listdir(folder):
                        os.remove(os.path.join(folder, file))
                messagebox.showinfo("Success", "Old data cleared successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear data: {str(e)}")
                
    def auto_refresh_logs(self):
        """Auto-refresh logs every 2 seconds for real-time monitoring"""
        def refresh():
            if self.scraping_active:
                self.refresh_logs()
            self.root.after(2000, refresh)  # Refresh every 2 seconds
            
        refresh()
        
    def refresh_logs(self):
        """Refresh log display with real-time streaming"""
        try:
            with open('logs/scraper_gui.log', 'r') as f:
                content = f.read()
            
            # Only update if content has changed
            current_content = self.log_text.get(1.0, tk.END)
            if content != current_content.strip():
                self.log_text.config(state=tk.NORMAL)
                self.log_text.delete(1.0, tk.END)
                self.log_text.insert(tk.END, content)
                self.log_text.config(state=tk.DISABLED)
                self.log_text.see(tk.END)
                
        except FileNotFoundError:
            self.log_text.config(state=tk.NORMAL)
            self.log_text.delete(1.0, tk.END)
            self.log_text.insert(tk.END, "No log file found yet. Logs will appear here once scraping starts.")
            self.log_text.config(state=tk.DISABLED)
            
    def clear_logs(self):
        """Clear log file"""
        if messagebox.askyesno("Confirm", "Clear all log files?"):
            try:
                for file in os.listdir('logs'):
                    if file.endswith('.log'):
                        os.remove(os.path.join('logs', file))
                self.refresh_logs()
                messagebox.showinfo("Success", "Logs cleared successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear logs: {str(e)}")
                
    def save_logs(self):
        """Save logs to file"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".log",
            filetypes=[("Log files", "*.log"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'w') as f:
                    f.write(self.log_text.get(1.0, tk.END))
                messagebox.showinfo("Success", f"Logs saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save logs: {str(e)}")
                
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists('settings.json'):
                with open('settings.json', 'r') as f:
                    settings = json.load(f)
                self.max_workers.set(settings.get('max_workers', 2))
                self.headless_mode.set(settings.get('headless_mode', True))
        except:
            pass
            
    def save_settings(self):
        """Save settings to file"""
        try:
            settings = {
                'max_workers': self.max_workers.get(),
                'headless_mode': self.headless_mode.get()
            }
            with open('settings.json', 'w') as f:
                json.dump(settings, f, indent=2)
            messagebox.showinfo("Success", "Settings saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")
            
    def start_scraping(self):
        """Start scraping process in separate thread"""
        if self.scraping_active:
            return
            
        # Validate inputs
        if not self.excel_file.get():
            messagebox.showerror("Error", "Please select an Excel file first!")
            return
            
        if not os.path.exists(self.excel_file.get()):
            messagebox.showerror("Error", f"Excel file not found: {self.excel_file.get()}")
            return
            
        self.scraping_active = True
        self.start_button.config(state=tk.DISABLED, text="⏳ Processing...")
        self.status_var.set("Scraping in progress...")
        
        # Start scraping in separate thread
        thread = threading.Thread(target=self.run_scraping)
        thread.daemon = True
        thread.start()
        
    def run_scraping(self):
        """Run the actual scraping process"""
        try:
            # Initialize scraper
            scraper = PortableScraper(self.headless_mode.get())
            
            # Read links from Excel file
            try:
                df = pd.read_excel(self.excel_file.get())
                # Look for URL columns (case insensitive)
                url_columns = [col for col in df.columns if 'url' in col.lower() or 'link' in col.lower()]
                
                if not url_columns:
                    messagebox.showerror("Error", "No URL column found in Excel file!")
                    return
                    
                links = df[url_columns[0]].dropna().tolist()
                self.total_urls = len(links)
                self.current_progress = 0
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read Excel file: {str(e)}")
                return
            
            # Process links
            results = []
            for i, link in enumerate(links):
                if not self.scraping_active:  # Allow cancellation
                    break
                    
                try:
                    due_amount = scraper.extract_due_amount(link)
                    results.append({'link': link, 'Due Amount': due_amount})
                    
                    # Update progress with due amount
                    self.current_progress = (i + 1) / self.total_urls * 100
                    self.update_progress(f"Processed {i+1}/{self.total_urls}: {link}", due_amount)
                    
                except Exception as e:
                    results.append({'link': link, 'Due Amount': f"Error: {str(e)}"})
                    self.update_progress(f"Error processing {link}: {str(e)}")
                    
            # Save results
            if results:
                df = pd.DataFrame(results)
                output_file = os.path.join('data', 'scraping_results.xlsx')
                df.to_excel(output_file, index=False)
                
                # Update UI
                self.update_results(f"Scraping complete! Processed {len(results)} URLs.\nResults saved to: {output_file}")
                self.status_var.set(f"Complete - {len(results)} URLs processed")
                
        except Exception as e:
            self.update_results(f"Error during scraping: {str(e)}")
            self.status_var.set("Error occurred")
            
        finally:
            self.scraping_active = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL, text="▶️ Start Scraping"))
            
    def update_progress(self, message, due_amount=None):
        """Update progress from thread with real-time monitoring including due amounts"""
        def update():
            self.progress_var.set(self.current_progress)
            self.progress_label.config(text=f"{int(self.current_progress)}% - {message}")
            
            # Update results text with timestamp and due amount
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.results_text.config(state=tk.NORMAL)
            
            if due_amount is not None:
                # Format the message to show due amount clearly
                formatted_message = f"[{timestamp}] {message} -> Due Amount: {due_amount}\n"
            else:
                formatted_message = f"[{timestamp}] {message}\n"
                
            self.results_text.insert(tk.END, formatted_message)
            self.results_text.config(state=tk.DISABLED)
            self.results_text.see(tk.END)
            
            # Update status bar with real-time info
            if "Processed" in message and due_amount is not None:
                self.status_var.set(f"Processing: {message} -> {due_amount}")
            elif "Processed" in message:
                self.status_var.set(f"Processing: {message}")
            elif "Error" in message:
                self.status_var.set(f"Error: {message[:50]}...")
                
            # Auto-refresh logs for real-time monitoring
            self.refresh_logs()
            
        self.root.after(0, update)
        
    def update_results(self, message):
        """Update results from thread"""
        def update():
            self.results_text.config(state=tk.NORMAL)
            self.results_text.insert(tk.END, message + "\n")
            self.results_text.config(state=tk.DISABLED)
            self.results_text.see(tk.END)
            
        self.root.after(0, update)
        
    def reset(self):
        """Reset the application"""
        self.scraping_active = False
        self.progress_var.set(0)
        self.progress_label.config(text="0% - Waiting to start...")
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)
        self.results_text.config(state=tk.DISABLED)
        self.status_var.set("Ready")
        self.start_button.config(state=tk.NORMAL, text="▶️ Start Scraping")
        
    def on_closing(self):
        """Handle application closing"""
        self.scraping_active = False
        self.save_settings()
        self.root.quit()

class PortableScraper:
    """Portable scraper implementation"""
    def __init__(self, headless=True):
        self.options = webdriver.ChromeOptions()
        if headless:
            self.options.add_argument('--headless')
        self.options.add_argument('--no-sandbox')
        self.options.add_argument('--disable-dev-shm-usage')
        self.options.add_argument('--disable-gpu')
        self.options.add_argument('--window-size=1024,768')
        self.options.add_argument('--disable-blink-features=AutomationControlled')
        self.options.add_experimental_option("excludeSwitches", ["enable-automation"])
        self.options.add_experimental_option('useAutomationExtension', False)
        
    def get_driver(self):
        """Get Chrome driver"""
        try:
            driver_path = ChromeDriverManager().install()
            service = Service(driver_path)
            return webdriver.Chrome(service=service, options=self.options)
        except Exception as e:
            raise Exception(f"ChromeDriver setup failed: {str(e)}")
            
    def extract_due_amount(self, url):
        """Extract due amount from URL"""
        driver = None
        try:
            driver = self.get_driver()
            driver.get(url)
            
            wait = WebDriverWait(driver, 10)
            
            # Try various selectors
            selectors = [
                "input[name='totalDue']",
                "input[id*=':r']",
                "input[aria-invalid='false'][disabled]",
                "input.MuiInputBase-input.MuiFilledInput-input.Mui-disabled",
                "//input[@name='totalDue']",
                "//input[contains(@id, ':r') and @disabled]",
            ]
            
            for selector in selectors:
                try:
                    if selector.startswith('//'):
                        element = wait.until(EC.presence_of_element_located((By.XPATH, selector)))
                    else:
                        element = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
                    
                    due_amount = element.get_attribute('value')
                    if due_amount:
                        return due_amount
                except:
                    continue
                    
            return "Not found"
            
        except TimeoutException:
            return "Timeout"
        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if driver:
                driver.quit()
            gc.collect()

def main():
    """Main function"""
    root = tk.Tk()
    app = ScraperGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
