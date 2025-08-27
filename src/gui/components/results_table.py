"""
Professional results table component with advanced features
"""

import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from typing import List, Dict, Any, Optional, Callable
from ..themes.modern_theme import ModernTheme


class ResultsTable:
    """Professional results table with sorting, filtering, and export capabilities"""
    
    def __init__(self, parent, theme: ModernTheme, on_row_select: Optional[Callable] = None):
        self.parent = parent
        self.theme = theme
        self.on_row_select = on_row_select
        
        # Data storage
        self.data = []
        self.filtered_data = []
        self.current_sort_column = None
        self.current_sort_reverse = False
        
        # Initialize variables
        self.search_var = tk.StringVar()
        self.status_filter_var = tk.StringVar(value="All")
        
        # Create the table
        self.create_table()
        self.create_toolbar()
        
        # Bind events
        self.bind_events()
    
    def create_table(self):
        """Create the main table widget"""
        # Create frame for table
        self.table_frame = self.theme.create_styled_frame(self.parent)
        self.table_frame.pack(fill=tk.BOTH, expand=True, padx=self.theme.get_spacing('sm'), 
                            pady=self.theme.get_spacing('sm'))
        
        # Create Treeview (table)
        columns = ('URL', 'Due_Amount', 'Status', 'Page_Title', 'Extraction_Time', 'Processing_Time')
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show='headings')
        
        # Configure columns
        column_configs = {
            'URL': {'width': 250, 'anchor': 'w'},
            'Due_Amount': {'width': 100, 'anchor': 'center'},
            'Status': {'width': 80, 'anchor': 'center'},
            'Page_Title': {'width': 200, 'anchor': 'w'},
            'Extraction_Time': {'width': 120, 'anchor': 'center'},
            'Processing_Time': {'width': 100, 'anchor': 'center'}
        }
        
        for col, config in column_configs.items():
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_by_column(c))
            self.tree.column(col, **config)
        
        # Create scrollbars
        v_scrollbar = ttk.Scrollbar(self.table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(self.table_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        # Configure grid weights
        self.table_frame.grid_rowconfigure(0, weight=1)
        self.table_frame.grid_columnconfigure(0, weight=1)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_table_select)
    
    def create_toolbar(self):
        """Create toolbar with search and filter options"""
        self.toolbar_frame = self.theme.create_styled_frame(self.parent)
        self.toolbar_frame.pack(fill=tk.X, padx=self.theme.get_spacing('sm'), 
                              pady=(0, self.theme.get_spacing('xs')))
        
        # Search frame
        search_frame = self.theme.create_styled_frame(self.toolbar_frame)
        search_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Search label
        search_label = self.theme.create_styled_label(search_frame, "Search:", 'body_small')
        search_label.pack(side=tk.LEFT, padx=(0, self.theme.get_spacing('sm')))
        
        # Search entry
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filter_data)
        self.search_entry = self.theme.create_styled_entry(search_frame, textvariable=self.search_var)
        self.search_entry.pack(side=tk.LEFT, padx=(0, self.theme.get_spacing('md')))
        self.search_entry.insert(0, "Search results...")
        
        # Filter frame
        filter_frame = self.theme.create_styled_frame(self.toolbar_frame)
        filter_frame.pack(side=tk.LEFT, padx=self.theme.get_spacing('lg'))
        
        # Status filter
        status_label = self.theme.create_styled_label(filter_frame, "Status:", 'body_small')
        status_label.pack(side=tk.LEFT, padx=(0, self.theme.get_spacing('sm')))
        
        self.status_filter_var = tk.StringVar(value="All")
        status_filter_combo = ttk.Combobox(filter_frame, textvariable=self.status_filter_var, 
                                          values=["All", "Success", "Error", "Timeout", "Failed"],
                                          state="readonly", width=10)
        status_filter_combo.pack(side=tk.LEFT, padx=(0, self.theme.get_spacing('md')))
        status_filter_combo.bind('<<ComboboxSelected>>', lambda e: self.filter_data())
        
        # Clear filters button
        clear_button = self.theme.create_styled_button(filter_frame, "Clear Filters", 
                                                     command=self.clear_filters, button_type='secondary')
        clear_button.pack(side=tk.LEFT, padx=self.theme.get_spacing('md'))
        
        # Export button
        export_button = self.theme.create_styled_button(filter_frame, "Export", 
                                                      command=self.export_filtered_data, button_type='success')
        export_button.pack(side=tk.LEFT, padx=self.theme.get_spacing('md'))
        
        # Results count
        self.results_count_label = self.theme.create_styled_label(filter_frame, "Results: 0", 'body_small')
        self.results_count_label.pack(side=tk.RIGHT, padx=self.theme.get_spacing('md'))
        
    
    def bind_events(self):
        """Bind table events"""
        # Double-click to open URL
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # Right-click context menu
        self.tree.bind('<Button-3>', self.show_context_menu)
        
        # Keyboard shortcuts
        self.tree.bind('<Control-f>', lambda e: self.focus_search())
        self.tree.bind('<Control-a>', lambda e: self.select_all())
        self.tree.bind('<Escape>', lambda e: self.clear_selection())
    
    def update_data(self, data: List[Dict[str, Any]]):
        """Update table with new data"""
        self.data = data
        self.filtered_data = data.copy()
        self.refresh_table()
        self.update_results_count()
    
    def add_single_result(self, result: Dict[str, Any]):
        """Add a single result to the table efficiently"""
        self.data.append(result)
        
        # Check if this result matches current filters
        search_term = self.search_var.get().lower()
        status_filter = self.status_filter_var.get()
        
        # Check search term
        search_match = True
        if search_term and search_term != "search results...":
            search_match = any(
                search_term in str(value).lower() 
                for value in result.values() 
                if value is not None
            )
        
        # Check status filter
        status_match = True
        if status_filter != "All":
            status_match = result.get('Status', '') == status_filter
        
        # Add to filtered data if it matches filters
        if search_match and status_match:
            self.filtered_data.append(result)
            
            # Add to table display
            values = []
            for col in self.tree['columns']:
                value = result.get(col, '')
                if isinstance(value, (int, float)):
                    value = f"{value:,.2f}" if col == 'Due_Amount' else f"{value:.2f}s"
                values.append(str(value) if value is not None else '')
            
            # Insert with status-based tags
            item = self.tree.insert('', 'end', values=values)
            
            # Apply row styling based on status
            status = result.get('Status', '')
            if status == 'Success':
                self.tree.tag_configure('success', background='#e6f4ea')  # Light green
                self.tree.item(item, tags=('success',))
            elif status == 'Error':
                self.tree.tag_configure('error', background='#fce8e6')  # Light red
                self.tree.item(item, tags=('error',))
            elif status == 'Timeout':
                self.tree.tag_configure('warning', background='#fff3e0')  # Light orange
                self.tree.item(item, tags=('warning',))
        
        # Update results count
        self.update_results_count()
    
    def refresh_table(self):
        """Refresh the table display"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add new items
        for row_data in self.filtered_data:
            values = []
            for col in self.tree['columns']:
                value = row_data.get(col, '')
                if isinstance(value, (int, float)):
                    value = f"{value:,.2f}" if col == 'Due_Amount' else f"{value:.2f}s"
                values.append(str(value) if value is not None else '')
            
            # Insert with status-based tags
            item = self.tree.insert('', 'end', values=values)
            
            # Apply row styling based on status
            status = row_data.get('Status', '')
            if status == 'Success':
                self.tree.tag_configure('success', background='#e6f4ea')  # Light green
                self.tree.item(item, tags=('success',))
            elif status == 'Error':
                self.tree.tag_configure('error', background='#fce8e6')  # Light red
                self.tree.item(item, tags=('error',))
            elif status == 'Timeout':
                self.tree.tag_configure('warning', background='#fff3e0')  # Light orange
                self.tree.item(item, tags=('warning',))
    
    def filter_data(self, *args):
        """Filter data based on search and status filters"""
        search_term = self.search_var.get().lower()
        status_filter = self.status_filter_var.get()
        
        self.filtered_data = []
        
        for row in self.data:
            # Check search term
            search_match = True
            if search_term and search_term != "search results...":
                search_match = any(
                    search_term in str(value).lower() 
                    for value in row.values() 
                    if value is not None
                )
            
            # Check status filter
            status_match = True
            if status_filter != "All":
                status_match = row.get('Status', '') == status_filter
            
            if search_match and status_match:
                self.filtered_data.append(row)
        
        self.refresh_table()
        self.update_results_count()
    
    def clear_filters(self):
        """Clear all filters"""
        self.search_var.set("")
        self.status_filter_var.set("All")
        self.filtered_data = self.data.copy()
        self.refresh_table()
        self.update_results_count()
    
    def sort_by_column(self, column):
        """Sort table by column"""
        if self.current_sort_column == column:
            self.current_sort_reverse = not self.current_sort_reverse
        else:
            self.current_sort_column = column
            self.current_sort_reverse = False
        
        # Sort the filtered data
        self.filtered_data.sort(
            key=lambda x: str(x.get(column, '')).lower(),
            reverse=self.current_sort_reverse
        )
        
        self.refresh_table()
        
        # Update column header to show sort direction
        for col in self.tree['columns']:
            if col == column:
                direction = " ▼" if self.current_sort_reverse else " ▲"
                self.tree.heading(col, text=f"{col}{direction}")
            else:
                self.tree.heading(col, text=col)
    
    def on_table_select(self, event):
        """Handle table selection"""
        selection = self.tree.selection()
        if selection and self.on_row_select:
            item = selection[0]
            values = self.tree.item(item, 'values')
            # Find the corresponding data row
            for row in self.filtered_data:
                if all(str(row.get(col, '')) == str(val) for col, val in zip(self.tree['columns'], values)):
                    self.on_row_select(row)
                    break
    
    def on_double_click(self, event):
        """Handle double-click on table row"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            values = self.tree.item(item, 'values')
            url = values[0]  # URL is first column
            
            # Open URL in default browser
            try:
                import webbrowser
                webbrowser.open(url)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open URL: {str(e)}")
    
    def show_context_menu(self, event):
        """Show right-click context menu"""
        selection = self.tree.selection()
        if not selection:
            return
        
        # Create context menu
        context_menu = tk.Menu(self.parent, tearoff=0)
        context_menu.add_command(label="Copy URL", command=self.copy_selected_url)
        context_menu.add_command(label="Copy Row Data", command=self.copy_selected_row)
        context_menu.add_separator()
        context_menu.add_command(label="Open URL", command=self.open_selected_url)
        
        # Show menu at cursor position
        context_menu.tk_popup(event.x_root, event.y_root)
    
    def copy_selected_url(self):
        """Copy selected URL to clipboard"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            values = self.tree.item(item, 'values')
            url = values[0]
            
            self.parent.clipboard_clear()
            self.parent.clipboard_append(url)
            messagebox.showinfo("Copied", "URL copied to clipboard")
    
    def copy_selected_row(self):
        """Copy selected row data to clipboard"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            values = self.tree.item(item, 'values')
            
            # Format as tab-separated values
            row_text = '\t'.join(str(v) for v in values)
            
            self.parent.clipboard_clear()
            self.parent.clipboard_append(row_text)
            messagebox.showinfo("Copied", "Row data copied to clipboard")
    
    def open_selected_url(self):
        """Open selected URL in default browser"""
        selection = self.tree.selection()
        if selection:
            item = selection[0]
            values = self.tree.item(item, 'values')
            url = values[0]
            
            try:
                import webbrowser
                webbrowser.open(url)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open URL: {str(e)}")
    
    def focus_search(self):
        """Focus the search entry"""
        self.search_entry.focus_set()
        self.search_entry.select_range(0, tk.END)
    
    def select_all(self):
        """Select all visible rows"""
        for item in self.tree.get_children():
            self.tree.selection_add(item)
    
    def clear_selection(self):
        """Clear table selection"""
        self.tree.selection_remove(self.tree.selection())
    
    def update_results_count(self):
        """Update the results count label"""
        try:
            total = len(self.data)
            filtered = len(self.filtered_data)
            
            if hasattr(self, 'results_count_label') and self.results_count_label:
                if total == filtered:
                    self.results_count_label.config(text=f"Results: {total}")
                else:
                    self.results_count_label.config(text=f"Results: {filtered} of {total}")
        except Exception:
            # Label might not be created yet, ignore the error
            pass
    
    def export_filtered_data(self):
        """Export filtered data to Excel"""
        if not self.filtered_data:
            messagebox.showwarning("Warning", "No data to export")
            return
        
        try:
            from tkinter import filedialog
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
                title="Export Filtered Results"
            )
            
            if filename:
                df = pd.DataFrame(self.filtered_data)
                df.to_excel(filename, index=False)
                messagebox.showinfo("Success", f"Data exported to {filename}")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data: {str(e)}")
    
    def get_selected_data(self) -> List[Dict[str, Any]]:
        """Get currently selected data"""
        selection = self.tree.selection()
        selected_data = []
        
        for item in selection:
            values = self.tree.item(item, 'values')
            # Find the corresponding data row
            for row in self.filtered_data:
                if all(str(row.get(col, '')) == str(val) for col, val in zip(self.tree['columns'], values)):
                    selected_data.append(row)
                    break
        
        return selected_data
    
    def clear_table(self):
        """Clear all data from the table"""
        self.data = []
        self.filtered_data = []
        self.refresh_table()
        self.update_results_count()
