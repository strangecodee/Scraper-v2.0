#!/usr/bin/env python3
"""
Simple & Creative Web Scraper GUI
Modern, minimalist interface with Excel save functionality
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
from selenium.common.exceptions import TimeoutException
import threading
import os
from datetime import datetime
import logging
from logging.handlers import RotatingFileHandler
import json
import gc

class SimpleScraperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌐 Web Scraper Pro")
        self.root.geometry("900x600")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(True, True)
        
        # Modern color scheme
        self.colors = {
            'bg': '#2c3e50',
            'fg': '#ecf0f1',
            'accent': '#3498db',
            'success': '#2ecc71',
            'warning': '#f39c12',
            'error': '#e74c3c',
            'card': '#34495e'
        }
        
        # Initialize variables
        self.excel_file = tk.StringVar()
        # Generate default filename with current date (simple format)
        current_date = datetime.now().strftime("%Y-%m-%d")
        self.output_file = tk.StringVar(value=f"Data_{current_date}.xlsx")
        self.max_workers = tk.IntVar(value=3)
        self.headless_mode = tk.BooleanVar(value=True)
        self.scraping_active = False
        self.current_progress = 0
        self.total_urls = 0
        self.scraping_results = None
        
        # Setup logging
        self.setup_logging()
        
        # Create GUI
        self.create_widgets()
        
        # Load settings
        self.load_settings()
        
    def setup_logging(self):
        """Setup logging configuration"""
        os.makedirs('logs', exist_ok=True)
        os.makedirs('data', exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                RotatingFileHandler('logs/simple_scraper.log', maxBytes=2*1024*1024, backupCount=2),
                logging.StreamHandler()
            ]
        )
        
    def create_widgets(self):
        """Create all GUI widgets with modern design"""
        # Main container with gradient background
        main_frame = tk.Frame(self.root, bg=self.colors['bg'], padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 20))
        
        title_label = tk.Label(header_frame, 
                             text="🌐 Web Scraper Pro", 
                             font=('Arial', 20, 'bold'),
                             fg=self.colors['fg'],
                             bg=self.colors['bg'])
        title_label.pack(side=tk.LEFT)
        
        version_label = tk.Label(header_frame,
                               text="Created by Anurag Maurya",
                               font=('Arial', 10),
                               fg='#95a5a6',
                               bg=self.colors['bg'])
        version_label.pack(side=tk.RIGHT)
        
        # Main content area
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel - Inputs
        left_panel = tk.Frame(content_frame, bg=self.colors['card'], padx=15, pady=15, relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        
        # Input section
        input_frame = tk.Frame(left_panel, bg=self.colors['card'])
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(input_frame, text="📂 Input Excel File:", 
                font=('Arial', 11, 'bold'),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(anchor=tk.W, pady=(0, 5))
        
        file_frame = tk.Frame(input_frame, bg=self.colors['card'])
        file_frame.pack(fill=tk.X, pady=5)
        
        tk.Entry(file_frame, textvariable=self.excel_file, 
                font=('Arial', 10),
                bg='#2c3e50', fg='white',
                relief=tk.FLAT, bd=2).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Button(file_frame, text="Browse", 
                 command=self.browse_excel,
                 bg=self.colors['accent'],
                 fg='white',
                 font=('Arial', 9, 'bold'),
                 relief=tk.FLAT,
                 padx=10).pack(side=tk.RIGHT)
        
        # Output section
        output_frame = tk.Frame(input_frame, bg=self.colors['card'])
        output_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(output_frame, text="💾 Output File:", 
                font=('Arial', 11, 'bold'),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(anchor=tk.W, pady=(10, 5))
        
        tk.Entry(output_frame, textvariable=self.output_file, 
                font=('Arial', 10),
                bg='#2c3e50', fg='white',
                relief=tk.FLAT, bd=2).pack(fill=tk.X, pady=5)
        
        tk.Button(output_frame, text="Choose Location", 
                 command=self.choose_output_location,
                 bg=self.colors['success'],
                 fg='white',
                 font=('Arial', 9, 'bold'),
                 relief=tk.FLAT,
                 padx=10).pack(pady=5)
        
        # Settings section
        settings_frame = tk.Frame(left_panel, bg=self.colors['card'])
        settings_frame.pack(fill=tk.X, pady=15)
        
        tk.Label(settings_frame, text="⚙️ Settings:", 
                font=('Arial', 11, 'bold'),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(anchor=tk.W, pady=(0, 10))
        
        # Headless mode
        headless_frame = tk.Frame(settings_frame, bg=self.colors['card'])
        headless_frame.pack(fill=tk.X, pady=5)
        tk.Checkbutton(headless_frame, text="Headless Mode", 
                      variable=self.headless_mode,
                      font=('Arial', 10),
                      fg=self.colors['fg'],
                      bg=self.colors['card'],
                      selectcolor=self.colors['bg']).pack(anchor=tk.W)
        
        # Max workers
        workers_frame = tk.Frame(settings_frame, bg=self.colors['card'])
        workers_frame.pack(fill=tk.X, pady=5)
        tk.Label(workers_frame, text="Max Workers:",
                font=('Arial', 10),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(side=tk.LEFT)
        tk.Spinbox(workers_frame, from_=1, to=5, 
                  textvariable=self.max_workers,
                  font=('Arial', 10),
                  width=5,
                  bg='#2c3e50', fg='white').pack(side=tk.RIGHT)
        
        # Action buttons
        button_frame = tk.Frame(left_panel, bg=self.colors['card'])
        button_frame.pack(fill=tk.X, pady=20)
        
        self.start_button = tk.Button(button_frame, text="🚀 Start Scraping", 
                                    command=self.start_scraping,
                                    bg=self.colors['success'],
                                    fg='white',
                                    font=('Arial', 12, 'bold'),
                                    relief=tk.FLAT,
                                    padx=20,
                                    pady=10)
        self.start_button.pack(fill=tk.X, pady=5)
        
        tk.Button(button_frame, text="🔄 Reset", 
                 command=self.reset,
                 bg=self.colors['warning'],
                 fg='white',
                 font=('Arial', 10, 'bold'),
                 relief=tk.FLAT,
                 padx=15).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        tk.Button(button_frame, text="❌ Exit", 
                 command=self.root.quit,
                 bg=self.colors['error'],
                 fg='white',
                 font=('Arial', 10, 'bold'),
                 relief=tk.FLAT,
                 padx=15).pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
        
        # Right panel - Progress and Results
        right_panel = tk.Frame(content_frame, bg=self.colors['card'], padx=15, pady=15, relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Progress section
        progress_frame = tk.Frame(right_panel, bg=self.colors['card'])
        progress_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(progress_frame, text="📊 Progress:", 
                font=('Arial', 11, 'bold'),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(anchor=tk.W)
        
        self.progress_var = tk.DoubleVar()
        progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, maximum=100)
        progress_bar.pack(fill=tk.X, pady=10)
        
        self.progress_label = tk.Label(progress_frame, 
                                     text="Ready to start scraping...",
                                     font=('Arial', 9),
                                     fg=self.colors['fg'],
                                     bg=self.colors['card'])
        self.progress_label.pack(anchor=tk.W)
        
        # Results section
        results_frame = tk.Frame(right_panel, bg=self.colors['card'])
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(results_frame, text="📋 Results:", 
                font=('Arial', 11, 'bold'),
                fg=self.colors['fg'],
                bg=self.colors['card']).pack(anchor=tk.W)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, 
                                                    height=12,
                                                    font=('Consolas', 9),
                                                    bg='#2c3e50',
                                                    fg='white',
                                                    relief=tk.FLAT)
        self.results_text.pack(fill=tk.BOTH, expand=True, pady=10)
        self.results_text.config(state=tk.DISABLED)
        
        # Results action buttons
        button_frame = tk.Frame(right_panel, bg=self.colors['card'])
        button_frame.pack(fill=tk.X, pady=10)
        
        self.save_button = tk.Button(button_frame, text="💾 Save Results", 
                                   command=self.save_results,
                                   bg=self.colors['accent'],
                                   fg='white',
                                   font=('Arial', 10, 'bold'),
                                   relief=tk.FLAT,
                                   state=tk.DISABLED)
        self.save_button.pack(side=tk.LEFT, padx=(0, 5), fill=tk.X, expand=True)
        
        self.open_button = tk.Button(button_frame, text="📂 Open Results", 
                                   command=self.open_results,
                                   bg=self.colors['success'],
                                   fg='white',
                                   font=('Arial', 10, 'bold'),
                                   relief=tk.FLAT,
                                   state=tk.DISABLED)
        self.open_button.pack(side=tk.RIGHT, padx=(5, 0), fill=tk.X, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar(value="🟢 Ready")
        status_bar = tk.Label(self.root, textvariable=self.status_var,
                            font=('Arial', 9),
                            fg=self.colors['fg'],
                            bg=self.colors['card'],
                            relief=tk.SUNKEN,
                            anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def browse_excel(self):
        """Browse for Excel file"""
        filename = filedialog.askopenfilename(
            title="Select Excel File with URLs",
            filetypes=[("Excel files", "*.xlsx;*.xls"), ("All files", "*.*")]
        )
        if filename:
            self.excel_file.set(filename)
            self.status_var.set("📂 Excel file selected")
            
    def choose_output_location(self):
        """Choose output file location"""
        # Generate new filename with current date (simple format)
        current_date = datetime.now().strftime("%Y-%m-%d")
        default_filename = f"Data_{current_date}.xlsx"
        
        filename = filedialog.asksaveasfilename(
            title="Save Results As",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=default_filename
        )
        if filename:
            self.output_file.set(filename)
            self.status_var.set("💾 Output location set")
            
    def save_results(self):
        """Save results to chosen location"""
        if self.scraping_results is not None:
            try:
                output_path = self.output_file.get()
                # If user didn't choose a specific location, generate filename with date
                if not output_path or "scraping_results" in output_path:
                    current_date = datetime.now().strftime("%Y-%m-%d")
                    output_path = f"Data_{current_date}.xlsx"
                    self.output_file.set(output_path)
                
                self.scraping_results.to_excel(output_path, index=False)
                messagebox.showinfo("Success", f"Results saved to:\n{output_path}")
                self.status_var.set("✅ Results saved successfully")
                self.open_button.config(state=tk.NORMAL)  # Enable open button after save
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save results:\n{str(e)}")
                self.status_var.set("❌ Save failed")
        else:
            messagebox.showwarning("Warning", "No results to save. Please run scraping first.")
            
    def open_results(self):
        """Open the latest results file"""
        if os.path.exists(self.output_file.get()):
            try:
                os.startfile(self.output_file.get())
                self.status_var.set("📂 Opened results file")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file:\n{str(e)}")
                self.status_var.set("❌ Failed to open file")
        else:
            messagebox.showwarning("Warning", "No results file found. Please save results first.")
            
    def start_scraping(self):
        """Start scraping process"""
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
        self.save_button.config(state=tk.DISABLED)
        self.status_var.set("🔄 Scraping in progress...")
        
        # Start scraping in separate thread
        thread = threading.Thread(target=self.run_scraping)
        thread.daemon = True
        thread.start()
        
    def run_scraping(self):
        """Run the actual scraping process"""
        try:
            # Initialize scraper
            scraper = SimpleScraper(self.headless_mode.get())
            
            # Read links from Excel file
            try:
                df = pd.read_excel(self.excel_file.get())
                # Look for URL columns (case insensitive)
                url_columns = [col for col in df.columns if 'url' in col.lower() or 'link' in col.lower()]
                
                if not url_columns:
                    self.update_results("❌ Error: No URL column found in Excel file!")
                    return
                    
                links = df[url_columns[0]].dropna().tolist()
                self.total_urls = len(links)
                self.current_progress = 0
                
            except Exception as e:
                self.update_results(f"❌ Error reading Excel file: {str(e)}")
                return
            
            # Process links
            results = []
            for i, link in enumerate(links):
                if not self.scraping_active:  # Allow cancellation
                    break
                    
                try:
                    due_amount = scraper.extract_due_amount(link)
                    results.append({'URL': link, 'Due_Amount': due_amount})
                    
                    # Update progress
                    self.current_progress = (i + 1) / self.total_urls * 100
                    self.update_progress(f"Processed {i+1}/{self.total_urls}", due_amount, link)
                    
                except Exception as e:
                    results.append({'URL': link, 'Due_Amount': f"Error: {str(e)}"})
                    self.update_progress(f"Error processing URL {i+1}", None, link)
                    
            # Store results
            if results:
                self.scraping_results = pd.DataFrame(results)
                self.update_results(f"✅ Scraping complete! Processed {len(results)} URLs.")
                self.status_var.set("✅ Scraping completed")
                self.save_button.config(state=tk.NORMAL)
            else:
                self.update_results("⚠️ No results were processed.")
                
        except Exception as e:
            self.update_results(f"❌ Error during scraping: {str(e)}")
            self.status_var.set("❌ Scraping failed")
            
        finally:
            self.scraping_active = False
            self.root.after(0, lambda: self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping"))
            
    def update_progress(self, message, due_amount=None, link=None):
        """Update progress from thread"""
        def update():
            self.progress_var.set(self.current_progress)
            progress_text = f"{int(self.current_progress)}% - {message}"
            if due_amount:
                progress_text += f" → ₹{due_amount}"
            self.progress_label.config(text=progress_text)
            
            # Update results text
            timestamp = datetime.now().strftime("%H:%M:%S")
            self.results_text.config(state=tk.NORMAL)
            
            if due_amount is not None:
                result_line = f"[{timestamp}] {message} → Due: ₹{due_amount}\n"
            else:
                result_line = f"[{timestamp}] {message}\n"
                
            self.results_text.insert(tk.END, result_line)
            self.results_text.config(state=tk.DISABLED)
            self.results_text.see(tk.END)
            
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
        self.scraping_results = None
        self.progress_var.set(0)
        self.progress_label.config(text="Ready to start scraping...")
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)
        self.results_text.config(state=tk.DISABLED)
        self.status_var.set("🟢 Ready")
        self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping")
        self.save_button.config(state=tk.DISABLED)
        self.open_button.config(state=tk.DISABLED)
        
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists('simple_settings.json'):
                with open('simple_settings.json', 'r') as f:
                    settings = json.load(f)
                self.max_workers.set(settings.get('max_workers', 3))
                self.headless_mode.set(settings.get('headless_mode', True))
                self.output_file.set(settings.get('output_file', 'scraping_results.xlsx'))
        except:
            pass
            
    def save_settings(self):
        """Save settings to file"""
        try:
            settings = {
                'max_workers': self.max_workers.get(),
                'headless_mode': self.headless_mode.get(),
                'output_file': self.output_file.get()
            }
            with open('simple_settings.json', 'w') as f:
                json.dump(settings, f, indent=2)
        except:
            pass
            
    def on_closing(self):
        """Handle application closing"""
        self.scraping_active = False
        self.save_settings()
        self.root.quit()

class SimpleScraper:
    """Simple scraper implementation"""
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
            
            # Try various selectors for due amount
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
    app = SimpleScraperGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
