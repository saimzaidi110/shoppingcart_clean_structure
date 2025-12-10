"""
Configuration file for Super Shop Billing System
Business logic and settings
"""

class Config:
    # Business Information
    SHOP_NAME = "SUPER SHOP"
    SHOP_TAGLINE = "Professional Billing System"
    
    # Tax & Discount Settings
    GST_RATE = 0.18  # 18%
    
    DISCOUNT_TIERS = [
        {'min': 10000, 'rate': 0.10},  # 10% for ≥10000
        {'min': 1000, 'rate': 0.05},   # 5% for ≥1000
        {'min': 0, 'rate': 0.00}       # No discount
    ]
    
    # Payment Methods
    PAYMENT_METHODS = ["Cash", "Card", "UPI", "Bank Transfer", "Wallet"]
    
    # Receipt Settings
    RECEIPT_FOLDER = "receipts"
    RECEIPT_WIDTH = 45  # Characters
    
    # Bill Number Settings
    BILL_PREFIX = "INV"
    BILL_NUMBER_MIN = 100000
    BILL_NUMBER_MAX = 999999
    
    # Database (for future expansion)
    DATABASE_FILE = "shop_data.db"
    
    # UI Settings
    ENABLE_ANIMATIONS = True
    NOTIFICATION_DURATION = 2000  # milliseconds
    
    @staticmethod
    def calculate_discount(total):
        """Calculate discount based on total amount"""
        for tier in Config.DISCOUNT_TIERS:
            if total >= tier['min']:
                discount = total * tier['rate']
                percent = int(tier['rate'] * 100)
                return discount, percent
        return 0, 0
    
    @staticmethod
    def calculate_gst(amount):
        """Calculate GST"""
        return amount * Config.GST_RATE
