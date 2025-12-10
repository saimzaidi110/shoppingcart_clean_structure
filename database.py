"""
Data management for Super Shop Billing System
Handles all data operations
"""

from datetime import datetime
import random
import os
import json

class Database:
    def __init__(self):
        self.items = {
            "Soap": 50,
            "Butter": 70,
            "Mouse": 100,
            "Bread": 45,
            "Milk": 90,
            "Eggs": 180
        }
        self.transaction_history = []
        self.load_data()
    
    def load_data(self):
        """Load data from file (future feature)"""
        pass
    
    def save_data(self):
        """Save data to file (future feature)"""
        pass
    
    def add_item(self, name, price):
        """Add new item to inventory"""
        self.items[name] = price
        self.save_data()
    
    def remove_item(self, name):
        """Remove item from inventory"""
        if name in self.items:
            del self.items[name]
            self.save_data()
            return True
        return False
    
    def update_price(self, name, new_price):
        """Update item price"""
        if name in self.items:
            old_price = self.items[name]
            self.items[name] = new_price
            self.save_data()
            return old_price
        return None
    
    def get_all_items(self):
        """Get all items"""
        return self.items.copy()
    
    def generate_bill_number(self):
        """Generate unique bill number"""
        from config import Config
        return f"{Config.BILL_PREFIX}-{random.randint(Config.BILL_NUMBER_MIN, Config.BILL_NUMBER_MAX)}"
    
    def save_transaction(self, bill_data):
        """Save transaction to history"""
        self.transaction_history.append({
            'timestamp': datetime.now(),
            'bill_number': bill_data['bill_number'],
            'customer': bill_data['customer'],
            'total': bill_data['total'],
            'items': bill_data['items']
        })
        self.save_data()
    
    def save_receipt_to_file(self, content, bill_number):
        """Save receipt to file"""
        from config import Config
        
        # Create receipts folder if doesn't exist
        if not os.path.exists(Config.RECEIPT_FOLDER):
            os.makedirs(Config.RECEIPT_FOLDER)
        
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{Config.RECEIPT_FOLDER}/Receipt_{bill_number}_{timestamp}.txt"
        
        # Save file
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        
        return filename
    
    def get_transaction_history(self):
        """Get all transactions"""
        return self.transaction_history.copy()
