"""
Modern professional theme for the web scraper GUI
"""

from typing import Dict, Any
import tkinter as tk
from tkinter import ttk


class ModernTheme:
    """Modern professional theme with consistent styling"""
    
    def __init__(self):
        self.colors = {
            # Primary colors
            'primary': '#2563eb',           # Blue
            'primary_hover': '#1d4ed8',     # Darker blue
            'secondary': '#64748b',         # Slate
            'accent': '#f59e0b',            # Amber
            
            # Background colors
            'bg_primary': '#ffffff',        # White
            'bg_secondary': '#f8fafc',     # Light gray
            'bg_tertiary': '#e2e8f0',      # Medium gray
            'bg_dark': '#1e293b',          # Dark slate
            
            # Text colors
            'text_primary': '#1e293b',     # Dark slate
            'text_secondary': '#64748b',   # Medium slate
            'text_light': '#94a3b8',       # Light slate
            'text_white': '#ffffff',       # White
            
            # Status colors
            'success': '#10b981',          # Green
            'warning': '#f59e0b',          # Amber
            'error': '#ef4444',            # Red
            'info': '#3b82f6',             # Blue
            
            # Border colors
            'border_light': '#e2e8f0',     # Light gray
            'border_medium': '#cbd5e1',    # Medium gray
            'border_dark': '#94a3b8',      # Dark gray
            
            # Table colors
            'table_header': '#f1f5f9',     # Very light gray
            'table_row_even': '#ffffff',   # White
            'table_row_odd': '#f8fafc',   # Very light gray
            'table_selection': '#dbeafe',  # Light blue
        }
        
        self.fonts = {
            'heading_large': ('Segoe UI', 24, 'bold'),
            'heading_medium': ('Segoe UI', 18, 'bold'),
            'heading_small': ('Segoe UI', 14, 'bold'),
            'body_large': ('Segoe UI', 12, 'normal'),
            'body_medium': ('Segoe UI', 11, 'normal'),
            'body_small': ('Segoe UI', 10, 'normal'),
            'monospace': ('Consolas', 10, 'normal'),
        }
        
        self.spacing = {
            'xs': 4,
            'sm': 8,
            'md': 16,
            'lg': 24,
            'xl': 32,
            'xxl': 48,
        }
        
        self.border_radius = 8
        self.shadow_offset = 2
    
    def apply_theme(self, root: tk.Tk):
        """Apply the modern theme to the root window"""
        # Configure ttk styles
        style = ttk.Style()
        
        # Configure common styles
        style.configure('Modern.TFrame', background=self.colors['bg_primary'])
        style.configure('Modern.TLabel', 
                       background=self.colors['bg_primary'],
                       foreground=self.colors['text_primary'],
                       font=self.fonts['body_medium'])
        
        style.configure('Modern.TButton',
                       background=self.colors['primary'],
                       foreground=self.colors['text_white'],
                       font=self.fonts['body_medium'],
                       borderwidth=0,
                       focuscolor='none')
        
        style.configure('Modern.TEntry',
                       fieldbackground=self.colors['bg_primary'],
                       borderwidth=1,
                       relief='solid',
                       font=self.fonts['body_medium'])
        
        style.configure('Modern.TCombobox',
                       fieldbackground=self.colors['bg_primary'],
                       borderwidth=1,
                       relief='solid',
                       font=self.fonts['body_medium'])
        
        style.configure('Modern.TSpinbox',
                       fieldbackground=self.colors['bg_primary'],
                       borderwidth=1,
                       relief='solid',
                       font=self.fonts['body_medium'])
        
        style.configure('Modern.TCheckbutton',
                       background=self.colors['bg_primary'],
                       font=self.fonts['body_medium'])
        
        # Configure progress bar styles - use correct ttk naming
        style.configure('Modern.Horizontal.TProgressbar',
                       background=self.colors['primary'],
                       troughcolor=self.colors['bg_tertiary'],
                       borderwidth=0)
        
        style.configure('Modern.Vertical.TProgressbar',
                       background=self.colors['primary'],
                       troughcolor=self.colors['bg_tertiary'],
                       borderwidth=0)
        
        # Configure Treeview (table) styles
        style.configure('Modern.Treeview',
                       background=self.colors['bg_primary'],
                       foreground=self.colors['text_primary'],
                       fieldbackground=self.colors['bg_primary'],
                       font=self.fonts['body_small'],
                       borderwidth=1,
                       relief='solid')
        
        style.configure('Modern.Treeview.Heading',
                       background=self.colors['table_header'],
                       foreground=self.colors['text_primary'],
                       font=self.fonts['body_small'],
                       borderwidth=1,
                       relief='solid')
        
        # Configure Notebook (tab) styles
        style.configure('Modern.TNotebook',
                       background=self.colors['bg_primary'],
                       borderwidth=0)
        
        style.configure('Modern.TNotebook.Tab',
                       background=self.colors['bg_secondary'],
                       foreground=self.colors['text_secondary'],
                       font=self.fonts['body_medium'],
                       padding=(self.spacing['md'], self.spacing['sm']),
                       borderwidth=1,
                       relief='solid')
        
        # Configure root window
        root.configure(bg=self.colors['bg_primary'])
        
        # Set default font
        default_font = self.fonts['body_medium']
        root.option_add('*Font', default_font)
    
    def create_styled_button(self, parent, text: str, command=None, 
                           button_type: str = 'primary', **kwargs) -> tk.Button:
        """Create a styled button with consistent appearance"""
        button_styles = {
            'primary': {
                'bg': self.colors['primary'],
                'fg': self.colors['text_white'],
                'activebackground': self.colors['primary_hover'],
                'activeforeground': self.colors['text_white'],
                'relief': 'flat',
                'borderwidth': 0,
                'padx': self.spacing['md'],
                'pady': self.spacing['sm'],
                'font': self.fonts['body_medium'],
                'cursor': 'hand2'
            },
            'secondary': {
                'bg': self.colors['secondary'],
                'fg': self.colors['text_white'],
                'activebackground': self.colors['text_secondary'],
                'activeforeground': self.colors['text_white'],
                'relief': 'flat',
                'borderwidth': 0,
                'padx': self.spacing['md'],
                'pady': self.spacing['sm'],
                'font': self.fonts['body_medium'],
                'cursor': 'hand2'
            },
            'success': {
                'bg': self.colors['success'],
                'fg': self.colors['text_white'],
                'activebackground': '#059669',
                'activeforeground': self.colors['text_white'],
                'relief': 'flat',
                'borderwidth': 0,
                'padx': self.spacing['md'],
                'pady': self.spacing['sm'],
                'font': self.fonts['body_medium'],
                'cursor': 'hand2'
            },
            'warning': {
                'bg': self.colors['warning'],
                'fg': self.colors['text_white'],
                'activebackground': '#d97706',
                'activeforeground': self.colors['text_white'],
                'relief': 'flat',
                'borderwidth': 0,
                'padx': self.spacing['md'],
                'pady': self.spacing['sm'],
                'font': self.fonts['body_medium'],
                'cursor': 'hand2'
            },
            'error': {
                'bg': self.colors['error'],
                'fg': self.colors['text_white'],
                'activebackground': '#dc2626',
                'activeforeground': self.colors['text_white'],
                'relief': 'flat',
                'borderwidth': 0,
                'padx': self.spacing['md'],
                'pady': self.spacing['sm'],
                'font': self.fonts['body_medium'],
                'cursor': 'hand2'
            }
        }
        
        style = button_styles.get(button_type, button_styles['primary'])
        style.update(kwargs)
        
        button = tk.Button(parent, text=text, command=command, **style)
        
        # Bind hover effects
        button.bind('<Enter>', lambda e: self._on_button_hover_enter(button, button_type))
        button.bind('<Leave>', lambda e: self._on_button_hover_leave(button, button_type))
        
        return button
    
    def _on_button_hover_enter(self, button: tk.Button, button_type: str):
        """Handle button hover enter event"""
        hover_colors = {
            'primary': self.colors['primary_hover'],
            'secondary': self.colors['text_secondary'],
            'success': '#059669',
            'warning': '#d97706',
            'error': '#dc2626'
        }
        button.configure(bg=hover_colors.get(button_type, self.colors['primary_hover']))
    
    def _on_button_hover_leave(self, button: tk.Button, button_type: str):
        """Handle button hover leave event"""
        normal_colors = {
            'primary': self.colors['primary'],
            'secondary': self.colors['secondary'],
            'success': self.colors['success'],
            'warning': self.colors['warning'],
            'error': self.colors['error']
        }
        button.configure(bg=normal_colors.get(button_type, self.colors['primary']))
    
    def create_styled_frame(self, parent, **kwargs) -> tk.Frame:
        """Create a styled frame with consistent appearance"""
        frame = tk.Frame(parent, 
                        bg=self.colors['bg_primary'],
                        relief='flat',
                        bd=0,
                        **kwargs)
        return frame
    
    def create_card_frame(self, parent, **kwargs) -> tk.Frame:
        """Create a card-style frame with shadow effect"""
        card = tk.Frame(parent,
                       bg=self.colors['bg_primary'],
                       relief='flat',
                       bd=1,
                       highlightbackground=self.colors['border_light'],
                       highlightthickness=1,
                       **kwargs)
        return card
    
    def create_styled_entry(self, parent, **kwargs) -> tk.Entry:
        """Create a styled entry widget"""
        entry = tk.Entry(parent,
                        bg=self.colors['bg_primary'],
                        fg=self.colors['text_primary'],
                        font=self.fonts['body_medium'],
                        relief='solid',
                        bd=1,
                        highlightbackground=self.colors['border_light'],
                        highlightthickness=1,
                        **kwargs)
        return entry
    
    def create_styled_label(self, parent, text: str, label_type: str = 'body', **kwargs) -> tk.Label:
        """Create a styled label with consistent typography"""
        font_map = {
            'heading_large': self.fonts['heading_large'],
            'heading_medium': self.fonts['heading_medium'],
            'heading_small': self.fonts['heading_small'],
            'body_large': self.fonts['body_large'],
            'body_medium': self.fonts['body_medium'],
            'body_small': self.fonts['body_small'],
            'monospace': self.fonts['monospace']
        }
        
        label = tk.Label(parent,
                        text=text,
                        bg=self.colors['bg_primary'],
                        fg=self.colors['text_primary'],
                        font=font_map.get(label_type, self.fonts['body_medium']),
                        **kwargs)
        return label
    
    def get_color(self, color_name: str) -> str:
        """Get a color by name"""
        return self.colors.get(color_name, '#000000')
    
    def get_font(self, font_name: str) -> tuple:
        """Get a font by name"""
        return self.fonts.get(font_name, self.fonts['body_medium'])
    
    def get_spacing(self, spacing_name: str) -> int:
        """Get spacing by name"""
        return self.spacing.get(spacing_name, 0)
