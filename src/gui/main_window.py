"""
Main application window for the web scraper
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import os
from datetime import datetime
from typing import List, Dict, Any, Optional

from .themes.modern_theme import ModernTheme
from .components.results_table import ResultsTable
from ..core.scraper import WebScraper
from ..core.data_processor import DataProcessor
from ..core.config_manager import ConfigManager
from ..utils.logger import logger


class MainWindow:
    """Main application window with professional design"""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🌐 Web Scraper Pro v2.0")
        try:
            self.root.state('zoomed')
        except:
            self.root.state('-zoomed', True)
        #self.root.geometry("800x650")
        #self.root.minsize(800, 550)
        
        # Initialize components
        self.theme = ModernTheme()
        self.config_manager = ConfigManager()
        self.data_processor = DataProcessor()
        
        # Apply theme
        self.theme.apply_theme(self.root)
        
        # Initialize variables
        self.excel_file = tk.StringVar()
        self.output_file = tk.StringVar()
        self.max_workers = tk.IntVar(value=self.config_manager.get('max_workers', 3))
        self.headless_mode = tk.BooleanVar(value=self.config_manager.get('headless_mode', True))
        self.timeout = tk.IntVar(value=self.config_manager.get('timeout', 10))
        self.retry_attempts = tk.IntVar(value=self.config_manager.get('retry_attempts', 3))
        
        # Scraping state
        self.scraping_active = False
        self.scraping_results = []
        self.current_progress = 0
        self.total_urls = 0
        
        # Create GUI
        self.create_widgets()
        
        # Load settings
        self.load_settings()
        
        # Setup closing handler
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Setup logging
        logger.info("Web Scraper Pro v2.0 started")
        self.root.update_idletasks()   # Let Tkinter calculate sizes
        self.root.geometry("")         # Reset to natural widget size

    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_container = self.theme.create_styled_frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=self.theme.get_spacing('sm'), 
                          pady=self.theme.get_spacing('sm'))
        
        # Header
        self.create_header(main_container)
        
        # Main content area
        content_frame = self.theme.create_styled_frame(main_container)
        content_frame.pack(fill=tk.BOTH, expand=True, pady=(self.theme.get_spacing('xs'), 0))
        
        # Left panel - Inputs and Settings
        left_panel = self.create_left_panel(content_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, self.theme.get_spacing('xs')))
        
        # Right panel - Progress and Results
        right_panel = self.create_right_panel(content_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Status bar
        self.create_status_bar(main_container)
    
    def create_header(self, parent):
        """Create application header"""
        header_frame = self.theme.create_styled_frame(parent)
        header_frame.pack(fill=tk.X, pady=(0, self.theme.get_spacing('sm')))
        
        # Title and version
        title_frame = self.theme.create_styled_frame(header_frame)
        title_frame.pack(side=tk.LEFT)
        
        title_label = self.theme.create_styled_label(title_frame, "🌐 Web Scraper Pro", 'heading_large')
        title_label.pack(side=tk.LEFT)
        
        version_label = self.theme.create_styled_label(title_frame, "v2.0", 'body_medium')
        version_label.pack(side=tk.LEFT, padx=(self.theme.get_spacing('xs'), 0))
        
        # Author and info
        info_frame = self.theme.create_styled_frame(header_frame)
        info_frame.pack(side=tk.RIGHT)
        
        author_label = self.theme.create_styled_label(info_frame, "Created by Anurag Maurya", 'body_small')
        author_label.pack(side=tk.RIGHT)
        
        # Separator
        separator = ttk.Separator(parent, orient='horizontal')
        separator.pack(fill=tk.X, pady=self.theme.get_spacing('sm'))
    
    def create_left_panel(self, parent):
        """Create left panel with inputs and settings"""
        left_panel = self.theme.create_card_frame(parent, padx=self.theme.get_spacing('sm'), 
                                                pady=self.theme.get_spacing('sm'))
        
        # Input section
        self.create_input_section(left_panel)
        
        # Settings section
        self.create_settings_section(left_panel)
        
        # Action buttons
        self.create_action_buttons(left_panel)
        
        return left_panel
    
    def create_input_section(self, parent):
        """Create input file selection section"""
        # Section header
        section_header = self.theme.create_styled_label(parent, "📂 Input Configuration", 'heading_small')
        section_header.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        # Input file selection
        input_frame = self.theme.create_styled_frame(parent)
        input_frame.pack(fill=tk.X, pady=(0, self.theme.get_spacing('xs')))
        
        input_label = self.theme.create_styled_label(input_frame, "Excel/CSV File:", 'body_medium')
        input_label.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        file_selection_frame = self.theme.create_styled_frame(input_frame)
        file_selection_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        self.file_entry = self.theme.create_styled_entry(file_selection_frame, textvariable=self.excel_file)
        self.file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, self.theme.get_spacing('xs')))
        
        browse_button = self.theme.create_styled_button(file_selection_frame, "Browse", 
                                                      command=self.browse_excel, button_type='secondary')
        browse_button.pack(side=tk.RIGHT)
        
        # File info
        self.file_info_label = self.theme.create_styled_label(input_frame, "", 'body_small')
        self.file_info_label.pack(anchor=tk.W, pady=(self.theme.get_spacing('xs'), 0))
        
        # Output file selection
        output_frame = self.theme.create_styled_frame(parent)
        output_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        output_label = self.theme.create_styled_label(output_frame, "💾 Output File:", 'body_medium')
        output_label.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        output_selection_frame = self.theme.create_styled_frame(output_frame)
        output_selection_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        self.output_entry = self.theme.create_styled_entry(output_selection_frame, textvariable=self.output_file)
        self.output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, self.theme.get_spacing('xs')))
        
        output_button = self.theme.create_styled_button(output_selection_frame, "Choose", 
                                                      command=self.choose_output_location, button_type='secondary')
        output_button.pack(side=tk.RIGHT)
        
        # Sample file button
        #sample_button = self.theme.create_styled_button(input_frame, "📋 Create Sample File", 
        #                                              command=self.create_sample_file, button_type='info')
        #sample_button.pack(pady=self.theme.get_spacing('xs'))
    
    def create_settings_section(self, parent):
        """Create settings configuration section"""
        # Section header
        section_header = self.theme.create_styled_label(parent, "⚙️ Scraping Settings", 'heading_small')
        section_header.pack(anchor=tk.W, pady=(self.theme.get_spacing('md'), self.theme.get_spacing('xs')))
        
        # Settings grid
        settings_frame = self.theme.create_styled_frame(parent)
        settings_frame.pack(fill=tk.X, pady=(0, self.theme.get_spacing('xs')))
        
        # Row 1: Headless mode and Max workers
        row1_frame = self.theme.create_styled_frame(settings_frame)
        row1_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        # Headless mode
        headless_frame = self.theme.create_styled_frame(row1_frame)
        headless_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        headless_check = tk.Checkbutton(headless_frame, text="Headless Mode", 
                                      variable=self.headless_mode,
                                      font=self.theme.get_font('body_medium'),
                                      fg=self.theme.get_color('text_primary'),
                                      bg=self.theme.get_color('bg_primary'),
                                      selectcolor=self.theme.get_color('bg_secondary'))
        headless_check.pack(anchor=tk.W)
        
        # Max workers
        workers_frame = self.theme.create_styled_frame(row1_frame)
        workers_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        workers_label = self.theme.create_styled_label(workers_frame, "Max Workers:", 'body_medium')
        workers_label.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        workers_spinbox = tk.Spinbox(workers_frame, from_=1, to=10, 
                                   textvariable=self.max_workers,
                                   font=self.theme.get_font('body_medium'),
                                   width=8,
                                   bg=self.theme.get_color('bg_primary'),
                                   fg=self.theme.get_color('text_primary'),
                                   relief='solid',
                                   bd=1)
        workers_spinbox.pack(anchor=tk.W)
        
        # Row 2: Timeout and Retry attempts
        row2_frame = self.theme.create_styled_frame(settings_frame)
        row2_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        # Timeout
        timeout_frame = self.theme.create_styled_frame(row2_frame)
        timeout_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        timeout_label = self.theme.create_styled_label(timeout_frame, "Timeout (seconds):", 'body_medium')
        timeout_label.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        timeout_spinbox = tk.Spinbox(timeout_frame, from_=5, to=60, 
                                   textvariable=self.timeout,
                                   font=self.theme.get_font('body_medium'),
                                   width=8,
                                   bg=self.theme.get_color('bg_primary'),
                                   fg=self.theme.get_color('text_primary'),
                                   relief='solid',
                                   bd=1)
        timeout_spinbox.pack(anchor=tk.W)
        
        # Retry attempts
        retry_frame = self.theme.create_styled_frame(row2_frame)
        retry_frame.pack(side=tk.RIGHT, fill=tk.X, expand=True)
        
        retry_label = self.theme.create_styled_label(retry_frame, "Retry Attempts:", 'body_medium')
        retry_label.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        retry_spinbox = tk.Spinbox(retry_frame, from_=1, to=5, 
                                 textvariable=self.retry_attempts,
                                 font=self.theme.get_font('body_medium'),
                                 width=8,
                                 bg=self.theme.get_color('bg_primary'),
                                 fg=self.theme.get_color('text_primary'),
                                 relief='solid',
                                 bd=1)
        retry_spinbox.pack(anchor=tk.W)
        
        # Row 3: Debug mode
        row3_frame = self.theme.create_styled_frame(settings_frame)
        row3_frame.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        # Debug mode checkbox
        self.debug_mode = tk.BooleanVar(value=self.config_manager.get('debug_mode', False))
        debug_check = tk.Checkbutton(row3_frame, text="🐛 Debug Mode (Show extraction details)", 
                                   variable=self.debug_mode,
                                   font=self.theme.get_font('body_medium'),
                                   bg=self.theme.get_color('bg_primary'),
                                   fg=self.theme.get_color('text_primary'),
                                   selectcolor=self.theme.get_color('bg_secondary'),
                                   activebackground=self.theme.get_color('bg_primary'),
                                   activeforeground=self.theme.get_color('text_primary'))
        debug_check.pack(anchor=tk.W)
    
    def create_action_buttons(self, parent):
        """Create action buttons section"""
        # Section header
        section_header = self.theme.create_styled_label(parent, "🚀 Actions", 'heading_small')
        section_header.pack(anchor=tk.W, pady=(self.theme.get_spacing('md'), self.theme.get_spacing('xs')))
        
        # Buttons frame
        buttons_frame = self.theme.create_styled_frame(parent)
        buttons_frame.pack(fill=tk.X, pady=(0, self.theme.get_spacing('xs')))
        
        # Start button
        self.start_button = self.theme.create_styled_button(buttons_frame, "🚀 Start Scraping", 
                                                          command=self.start_scraping, button_type='success')
        self.start_button.pack(fill=tk.X, pady=(0, self.theme.get_spacing('xs')))
        
        # Control buttons
        control_frame = self.theme.create_styled_frame(buttons_frame)
        control_frame.pack(fill=tk.X)
        
        self.stop_button = self.theme.create_styled_button(control_frame, "⏹️ Stop", 
                                                         command=self.stop_scraping, button_type='error')
        self.stop_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, self.theme.get_spacing('xs')))
        
        reset_button = self.theme.create_styled_button(control_frame, "🔄 Reset", 
                                                     command=self.reset_application, button_type='warning')
        reset_button.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(self.theme.get_spacing('xs'), 0))
        
        # Additional buttons
        additional_frame = self.theme.create_styled_frame(buttons_frame)
        additional_frame.pack(fill=tk.X, pady=(self.theme.get_spacing('sm'), 0))
        
        save_button = self.theme.create_styled_button(additional_frame, "💾 Save Results", 
                                                    command=self.save_results, button_type='primary')
        save_button.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, self.theme.get_spacing('xs')))
        
        open_button = self.theme.create_styled_button(additional_frame, "📂 Open Results", 
                                                    command=self.open_results, button_type='secondary')
        open_button.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(self.theme.get_spacing('xs'), 0))
    
    def create_right_panel(self, parent):
        """Create right panel with progress and results"""
        right_panel = self.theme.create_card_frame(parent, padx=self.theme.get_spacing('sm'), 
                                                 pady=self.theme.get_spacing('sm'))
        
        # Progress section
        self.create_progress_section(right_panel)
        
        # Results section
        self.create_results_section(right_panel)
        
        return right_panel
    
    def create_progress_section(self, parent):
        """Create progress monitoring section"""
        # Section header
        section_header = self.theme.create_styled_label(parent, "📊 Progress Monitor", 'heading_small')
        section_header.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        # Progress bar
        progress_frame = self.theme.create_styled_frame(parent)
        progress_frame.pack(fill=tk.X, pady=(0, self.theme.get_spacing('xs')))
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, style='Modern.Horizontal.TProgressbar')
        self.progress_bar.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
        
        # Progress labels
        self.progress_label = self.theme.create_styled_label(progress_frame, "Ready to start scraping...", 'body_medium')
        self.progress_label.pack(anchor=tk.W)
        
        self.detail_label = self.theme.create_styled_label(progress_frame, "", 'body_small')
        self.detail_label.pack(anchor=tk.W)
        
        # Separator
        separator = ttk.Separator(parent, orient='horizontal')
        separator.pack(fill=tk.X, pady=self.theme.get_spacing('xs'))
    
    def create_results_section(self, parent):
        """Create results display section"""
        # Section header
        section_header = self.theme.create_styled_label(parent, "📋 Scraping Results", 'heading_small')
        section_header.pack(anchor=tk.W, pady=(0, self.theme.get_spacing('xs')))
        
        # Results table
        self.results_table = ResultsTable(parent, self.theme, on_row_select=self.on_row_select)
        
        # Summary frame
        summary_frame = self.theme.create_styled_frame(parent)
        summary_frame.pack(fill=tk.X, pady=(self.theme.get_spacing('xs'), 0))
        
        self.summary_label = self.theme.create_styled_label(summary_frame, "No results yet", 'body_medium')
        self.summary_label.pack(side=tk.LEFT)
        
        # Export options
        export_frame = self.theme.create_styled_frame(summary_frame)
        export_frame.pack(side=tk.RIGHT)
        
        export_advanced_button = self.theme.create_styled_button(export_frame, "📊 Export Advanced", 
                                                               command=self.export_advanced, button_type='info')
        export_advanced_button.pack(side=tk.RIGHT, padx=(self.theme.get_spacing('xs'), 0))
    
    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_var = tk.StringVar(value="🟢 Ready")
        status_bar = tk.Label(parent, textvariable=self.status_var,
                            font=self.theme.get_font('body_small'),
                            fg=self.theme.get_color('text_secondary'),
                            bg=self.theme.get_color('bg_secondary'),
                            relief=tk.SUNKEN,
                            anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X, pady=(self.theme.get_spacing('xs'), 0))
    
    def browse_excel(self):
        """Browse for Excel/CSV file"""
        filename = filedialog.askopenfilename(
            title="Select Excel/CSV File with URLs",
            filetypes=[
                ("Excel files", "*.xlsx;*.xls"),
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.excel_file.set(filename)
            self.update_file_info(filename)
            self.status_var.set("📂 Input file selected")
    
    def update_file_info(self, file_path: str):
        """Update file information display"""
        file_info = self.data_processor.get_file_info(file_path)
        if 'error' not in file_info:
            info_text = f"📄 {file_info['name']} | {file_info['size']} | Modified: {file_info['modified']}"
            self.file_info_label.config(text=info_text)
        else:
            self.file_info_label.config(text=f"❌ {file_info['error']}")
    
    def choose_output_location(self):
        """Choose output file location"""
        current_date = datetime.now().strftime("%Y-%m-%d")
        default_filename = f"Scraping_Results_{current_date}.xlsx"
        
        filename = filedialog.asksaveasfilename(
            title="Save Results As",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=default_filename
        )
        if filename:
            self.output_file.set(filename)
            self.status_var.set("💾 Output location set")
    
    def create_sample_file(self):
        """Create a sample Excel file"""
        try:
            filename = filedialog.asksaveasfilename(
                title="Save Sample File As",
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile="sample_urls.xlsx"
            )
            if filename:
                if self.data_processor.create_sample_excel(filename):
                    messagebox.showinfo("Success", f"Sample file created: {filename}")
                    self.status_var.set("✅ Sample file created")
                else:
                    messagebox.showerror("Error", "Failed to create sample file")
        except Exception as e:
            messagebox.showerror("Error", f"Error creating sample file: {str(e)}")
    
    def start_scraping(self):
        """Start the scraping process"""
        if self.scraping_active:
            return
        
        # Validate inputs
        if not self.excel_file.get():
            messagebox.showerror("Error", "Please select an input file first!")
            return
        
        if not os.path.exists(self.excel_file.get()):
            messagebox.showerror("Error", f"Input file not found: {self.excel_file.get()}")
            return
        
        # Read URLs from file
        urls, error = self.data_processor.read_urls_from_file(self.excel_file.get())
        if error:
            messagebox.showerror("Error", error)
            return
        
        if not urls:
            messagebox.showwarning("Warning", "No valid URLs found in the file!")
            return
        
        # Start scraping
        self.scraping_active = True
        self.total_urls = len(urls)
        self.current_progress = 0
        self.scraping_results = []
        
        # Update UI
        self.start_button.config(state=tk.DISABLED, text="⏳ Processing...")
        self.status_var.set("🔄 Scraping in progress...")
        self.progress_label.config(text=f"Starting... 0/{self.total_urls} URLs")
        
        # Clear previous results
        self.results_table.clear_table()
        
        # Start scraping in separate thread
        thread = threading.Thread(target=self.run_scraping, args=(urls,))
        thread.daemon = True
        thread.start()
    
    def run_scraping(self, urls: List[str]):
        """Run the actual scraping process"""
        try:
            # Create scraper with current configuration
            config = {
                'max_workers': self.max_workers.get(),
                'headless_mode': self.headless_mode.get(),
                'timeout': self.timeout.get(),
                'retry_attempts': self.retry_attempts.get(),
                'debug_mode': self.debug_mode.get(),
                'chrome_options': self.config_manager.get('chrome_options', []),
                'user_agent': self.config_manager.get('user_agent', '')
            }
            
            scraper = WebScraper(config)
            
            # Process URLs with progress callback
            results = scraper.scrape_multiple_urls(urls, self.update_progress)
            
            # Store results
            self.scraping_results = results
            
            # Update UI only if scraping is still active
            if self.scraping_active:
                try:
                    self.root.after(0, self.scraping_completed)
                except Exception:
                    # GUI is closed, ignore the error
                    pass
            
        except Exception as e:
            logger.error(f"Error during scraping: {e}")
            if self.scraping_active:
                try:
                    self.root.after(0, lambda: self.scraping_error(str(e)))
                except Exception:
                    # GUI is closed, ignore the error
                    pass
        finally:
            self.scraping_active = False
    
    def update_progress(self, url: str, result: Dict[str, Any], current: int, total: int):
        """Update progress from scraping thread"""
        def update():
            try:
                # Check if GUI is still active
                if not self.scraping_active:
                    return
                
                self.current_progress = (current / total) * 100
                self.progress_var.set(self.current_progress)
                
                # Update progress labels
                self.progress_label.config(text=f"Processing... {current}/{total} URLs")
                
                # Update detail label
                status = result.get('Status', 'Unknown')
                due_amount = result.get('Due_Amount', 'N/A')
                detail_text = f"Last: {status} | Due: {due_amount}"
                self.detail_label.config(text=detail_text)
                
                # Add result to table efficiently (only add new result)
                self.results_table.add_single_result(result)
                
                # Update summary periodically (every 10 results)
                if current % 10 == 0 or current == total:
                    self.update_summary()
            except Exception as e:
                # GUI might be closed, ignore the error
                pass
        
        try:
            self.root.after(0, update)
        except Exception:
            # GUI is closed, ignore the error
            pass
    
    def scraping_completed(self):
        """Handle scraping completion"""
        try:
            self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping")
            self.status_var.set("✅ Scraping completed")
            self.progress_label.config(text=f"Completed! Processed {len(self.scraping_results)} URLs")
            
            # Show completion message
            messagebox.showinfo("Success", f"Scraping completed!\nProcessed {len(self.scraping_results)} URLs")
        except Exception:
            # GUI might be closed, ignore the error
            pass
    
    def scraping_error(self, error_message: str):
        """Handle scraping error"""
        try:
            self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping")
            self.status_var.set("❌ Scraping failed")
            self.progress_label.config(text="Error occurred during scraping")
            
            messagebox.showerror("Error", f"Scraping failed:\n{error_message}")
        except Exception:
            # GUI might be closed, ignore the error
            pass
    
    def stop_scraping(self):
        """Stop the scraping process"""
        if self.scraping_active:
            self.scraping_active = False
            self.status_var.set("⏹️ Scraping stopped")
            self.progress_label.config(text="Scraping stopped by user")
            self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping")
    
    def reset_application(self):
        """Reset the application state"""
        self.scraping_active = False
        self.scraping_results = []
        self.current_progress = 0
        self.total_urls = 0
        
        # Reset UI
        self.progress_var.set(0)
        self.progress_label.config(text="Ready to start scraping...")
        self.detail_label.config(text="")
        self.results_table.clear_table()
        self.summary_label.config(text="No results yet")
        self.start_button.config(state=tk.NORMAL, text="🚀 Start Scraping")
        self.status_var.set("🟢 Ready")
    
    def save_results(self):
        """Save results to file"""
        if not self.scraping_results:
            messagebox.showwarning("Warning", "No results to save. Please run scraping first.")
            return
        
        try:
            output_path = self.output_file.get()
            if not output_path:
                # Generate default filename
                current_date = datetime.now().strftime("%Y-%m-%d")
                output_path = f"Scraping_Results_{current_date}.xlsx"
                self.output_file.set(output_path)
            
            # Export results
            if self.data_processor.export_results_advanced(self.scraping_results, output_path):
                messagebox.showinfo("Success", f"Results saved to:\n{output_path}")
                self.status_var.set("✅ Results saved successfully")
            else:
                messagebox.showerror("Error", "Failed to save results")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save results:\n{str(e)}")
    
    def export_advanced(self):
        """Export results with advanced formatting"""
        if not self.scraping_results:
            messagebox.showwarning("Warning", "No results to export. Please run scraping first.")
            return
        
        try:
            filename = filedialog.asksaveasfilename(
                title="Export Advanced Results",
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                initialfile=f"Advanced_Results_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
            )
            
            if filename:
                if self.data_processor.export_results_advanced(self.scraping_results, filename):
                    messagebox.showinfo("Success", f"Advanced export completed:\n{filename}")
                    self.status_var.set("✅ Advanced export completed")
                else:
                    messagebox.showerror("Error", "Advanced export failed")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Advanced export failed:\n{str(e)}")
    
    def open_results(self):
        """Open the results file"""
        if not self.output_file.get() or not os.path.exists(self.output_file.get()):
            messagebox.showwarning("Warning", "No results file found. Please save results first.")
            return
        
        try:
            os.startfile(self.output_file.get())
            self.status_var.set("📂 Opened results file")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open file:\n{str(e)}")
    
    def on_row_select(self, row_data: Dict[str, Any]):
        """Handle row selection in results table"""
        # Update detail label with selected row info
        url = row_data.get('URL', 'N/A')
        status = row_data.get('Status', 'N/A')
        due_amount = row_data.get('Due_Amount', 'N/A')
        
        detail_text = f"Selected: {status} | Due: {due_amount}"
        self.detail_label.config(text=detail_text)
    
    def update_summary(self):
        """Update results summary"""
        if not self.scraping_results:
            self.summary_label.config(text="No results yet")
            return
        
        total = len(self.scraping_results)
        successful = len([r for r in self.scraping_results if r.get('Status') == 'Success'])
        failed = total - successful
        
        summary_text = f"Total: {total} | Success: {successful} | Failed: {failed}"
        self.summary_label.config(text=summary_text)
    
    def load_settings(self):
        """Load application settings"""
        try:
            # Set default output filename
            current_date = datetime.now().strftime("%Y-%m-%d")
            if not self.output_file.get():
                self.output_file.set(f"Scraping_Results_{current_date}.xlsx")
            
            # Load configuration
            self.max_workers.set(self.config_manager.get('max_workers', 3))
            self.headless_mode.set(self.config_manager.get('headless_mode', True))
            self.timeout.set(self.config_manager.get('timeout', 10))
            self.retry_attempts.set(self.config_manager.get('retry_attempts', 3))
            
        except Exception as e:
            logger.error(f"Error loading settings: {e}")
    
    def save_settings(self):
        """Save application settings"""
        try:
            # Update configuration
            self.config_manager.update({
                'max_workers': self.max_workers.get(),
                'headless_mode': self.headless_mode.get(),
                'timeout': self.timeout.get(),
                'retry_attempts': self.retry_attempts.get()
            })
            
            # Save to file
            self.config_manager.save_config()
            
        except Exception as e:
            logger.error(f"Error saving settings: {e}")
    
    def on_closing(self):
        """Handle application closing"""
        try:
            # Stop any active scraping
            self.scraping_active = False
            
            # Save settings
            self.save_settings()
            
            # Log closure
            logger.info("Web Scraper Pro v2.0 closed")
            
            # Destroy the window
            self.root.destroy()
        except Exception as e:
            logger.error(f"Error during application closure: {e}")
            # Force quit if there's an error
            self.root.quit()
