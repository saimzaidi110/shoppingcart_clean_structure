"""
Reusable UI Components for Super Shop Billing System
"""

from tkinter import *
from styles import Colors, Fonts, Dimensions, ButtonStyles

class StyledButton:
    """Professional styled button with hover effects"""
    
    @staticmethod
    def create(parent, text, command, style='primary', width=None):
        """Create styled button"""
        
        # Get style
        if style == 'primary':
            btn_style = ButtonStyles.primary()
            hover_color = Colors.INFO_HOVER
            normal_color = Colors.INFO
        elif style == 'success':
            btn_style = ButtonStyles.success()
            hover_color = Colors.SUCCESS_HOVER
            normal_color = Colors.SUCCESS
        elif style == 'danger':
            btn_style = ButtonStyles.danger()
            hover_color = Colors.DANGER_HOVER
            normal_color = Colors.DANGER
        elif style == 'warning':
            btn_style = ButtonStyles.warning()
            hover_color = Colors.WARNING_HOVER
            normal_color = Colors.WARNING
        else:
            btn_style = ButtonStyles.primary()
            hover_color = Colors.INFO_HOVER
            normal_color = Colors.INFO
        
        # Create button
        btn = Button(parent, text=text, command=command, **btn_style)
        
        if width:
            btn.config(width=width)
        
        # Add hover effects
        btn.bind("<Enter>", lambda e: btn.config(bg=hover_color))
        btn.bind("<Leave>", lambda e: btn.config(bg=normal_color))
        
        return btn

class SectionHeader:
    """Professional section header"""
    
    @staticmethod
    def create(parent, text, bg_color):
        """Create section header"""
        header = Frame(parent, bg=bg_color, height=Dimensions.SECTION_HEADER_HEIGHT)
        header.pack(fill=X)
        header.pack_propagate(False)
        
        Label(header, text=text, 
              font=(Fonts.FAMILY, Fonts.LARGE, Fonts.BOLD),
              bg=bg_color, fg='white').pack(pady=15)
        
        return header

class StyledEntry:
    """Professional styled entry field"""
    
    @staticmethod
    def create(parent, width=None, **kwargs):
        """Create styled entry"""
        entry = Entry(parent,
                     font=(Fonts.FAMILY, Fonts.SMALL),
                     relief=SOLID,
                     bd=1,
                     highlightthickness=1,
                     highlightbackground=Colors.BORDER_LIGHT,
                     **kwargs)
        
        if width:
            entry.config(width=width)
        
        return entry

class ProductCard:
    """Product display card"""
    
    @staticmethod
    def create(parent, item_name, price, qty_var, bg_color):
        """Create product card"""
        item_frame = Frame(parent, bg=bg_color, pady=8, relief=FLAT)
        item_frame.pack(fill=X, padx=5, pady=2)
        
        # Icon
        Label(item_frame, text="🛍️", font=(Fonts.FAMILY, Fonts.MEDIUM),
              bg=bg_color).pack(side=LEFT, padx=(10, 5))
        
        # Item name
        Label(item_frame, text=item_name,
              font=(Fonts.FAMILY, Fonts.NORMAL, Fonts.BOLD),
              bg=bg_color, anchor=W, width=12).pack(side=LEFT, padx=5)
        
        # Price
        Label(item_frame, text=f"Rs {price}",
              font=(Fonts.FAMILY, Fonts.NORMAL),
              bg=bg_color, fg=Colors.TEXT_DARK, width=8).pack(side=LEFT, padx=5)
        
        # Quantity controls
        qty_frame = Frame(item_frame, bg=bg_color)
        qty_frame.pack(side=RIGHT, padx=10)
        
        Label(qty_frame, text="Qty:",
              font=(Fonts.FAMILY, Fonts.XSMALL),
              bg=bg_color, fg=Colors.TEXT_MEDIUM).pack(side=LEFT, padx=(0, 5))
        
        qty_entry = Entry(qty_frame, textvariable=qty_var,
                         font=(Fonts.FAMILY, Fonts.NORMAL, Fonts.BOLD),
                         width=6, justify=CENTER, relief=SOLID, bd=1,
                         highlightthickness=2,
                         highlightbackground=Colors.INFO,
                         highlightcolor=Colors.INFO_HOVER)
        qty_entry.pack(side=LEFT)
        
        return item_frame

class Notification:
    """Toast-style notification"""
    
    @staticmethod
    def show(parent, message, type='info'):
        """Show notification"""
        colors = {
            'success': Colors.SUCCESS,
            'error': Colors.DANGER,
            'info': Colors.INFO,
            'warning': Colors.WARNING
        }
        
        notif = Label(parent, text=message,
                     font=(Fonts.FAMILY, Fonts.SMALL, Fonts.BOLD),
                     bg=colors.get(type, Colors.INFO),
                     fg='white', padx=20, pady=10)
        notif.place(relx=0.5, rely=0.05, anchor=CENTER)
        
        # Auto-hide after 2 seconds
        from config import Config
        parent.after(Config.NOTIFICATION_DURATION, notif.destroy)
