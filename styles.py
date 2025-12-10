"""
Style Configuration for Super Shop Billing System
Contains all colors, fonts, and UI styling constants
"""

# ==================== COLOR PALETTE ====================
class Colors:
    # Primary Colors
    PRIMARY = "#1abc9c"
    PRIMARY_DARK = "#16a085"
    
    # Header Colors
    HEADER_BG = "#2c3e50"
    HEADER_TEXT = "#ffffff"
    
    # Section Headers
    PRODUCTS_HEADER = "#3498db"
    CART_HEADER = "#e67e22"
    BILLING_HEADER = "#9b59b6"
    INVENTORY_HEADER = "#34495e"
    
    # Button Colors
    SUCCESS = "#27ae60"
    SUCCESS_HOVER = "#229954"
    
    WARNING = "#e67e22"
    WARNING_HOVER = "#ca6f1e"
    
    DANGER = "#e74c3c"
    DANGER_HOVER = "#c0392b"
    
    INFO = "#3498db"
    INFO_HOVER = "#2980b9"
    
    NEUTRAL = "#95a5a6"
    NEUTRAL_HOVER = "#7f8c8d"
    
    # Background Colors
    BG_LIGHT = "#ecf0f1"
    BG_WHITE = "#ffffff"
    BG_GRAY = "#f8f9fa"
    
    # Text Colors
    TEXT_DARK = "#2c3e50"
    TEXT_MEDIUM = "#7f8c8d"
    TEXT_LIGHT = "#95a5a6"
    
    # Border Colors
    BORDER_LIGHT = "#bdc3c7"
    BORDER_MEDIUM = "#95a5a6"

# ==================== FONTS ====================
class Fonts:
    FAMILY = "Arial"
    MONO_FAMILY = "Courier New"
    
    # Sizes
    HUGE = 32
    XLARGE = 28
    LARGE = 15
    MEDIUM = 12
    NORMAL = 11
    SMALL = 10
    XSMALL = 9
    
    # Weights
    BOLD = "bold"
    NORMAL_WEIGHT = "normal"

# ==================== DIMENSIONS ====================
class Dimensions:
    # Window
    WINDOW_WIDTH = 1400
    WINDOW_HEIGHT = 800
    
    # Header
    HEADER_HEIGHT = 80
    
    # Section Headers
    SECTION_HEADER_HEIGHT = 55
    
    # Buttons
    BUTTON_PADDING_Y = 12
    BUTTON_PADDING_X = 20
    
    # Spacing
    PADDING_SMALL = 5
    PADDING_MEDIUM = 10
    PADDING_LARGE = 15
    PADDING_XLARGE = 25

# ==================== STYLING PRESETS ====================
class ButtonStyles:
    @staticmethod
    def primary():
        return {
            'bg': Colors.INFO,
            'fg': 'white',
            'font': (Fonts.FAMILY, Fonts.MEDIUM, Fonts.BOLD),
            'relief': 'flat',
            'cursor': 'hand2',
            'bd': 0
        }
    
    @staticmethod
    def success():
        return {
            'bg': Colors.SUCCESS,
            'fg': 'white',
            'font': (Fonts.FAMILY, Fonts.MEDIUM, Fonts.BOLD),
            'relief': 'flat',
            'cursor': 'hand2',
            'bd': 0
        }
    
    @staticmethod
    def danger():
        return {
            'bg': Colors.DANGER,
            'fg': 'white',
            'font': (Fonts.FAMILY, Fonts.MEDIUM, Fonts.BOLD),
            'relief': 'flat',
            'cursor': 'hand2',
            'bd': 0
        }
    
    @staticmethod
    def warning():
        return {
            'bg': Colors.WARNING,
            'fg': 'white',
            'font': (Fonts.FAMILY, Fonts.MEDIUM, Fonts.BOLD),
            'relief': 'flat',
            'cursor': 'hand2',
            'bd': 0
        }
