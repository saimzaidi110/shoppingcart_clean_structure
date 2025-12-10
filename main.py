"""
Super Shop Billing System - Main Application
A professional billing system for retail shops

Author: Syed Saim Abbas Zaidi
ID: BAI-25F-621
University: SMIU
Instructor: Sir Hassan
"""

from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime

# Import custom modules
from styles import Colors, Fonts, Dimensions
from config import Config
from database import Database
from ui_components import (StyledButton, SectionHeader, StyledEntry, 
                          ProductCard, Notification)

class BillingSystem:
    def __init__(self, root):
        self.root = root
        self.db = Database()
        self.quantities = {}
        
        self.setup_window()
        self.create_ui()
        self.load_products()
    
    def setup_window(self):
        """Configure main window"""
        self.root.title(f"{Config.SHOP_NAME} - {Config.SHOP_TAGLINE}")
        self.root.geometry(f"{Dimensions.WINDOW_WIDTH}x{Dimensions.WINDOW_HEIGHT}")
        self.root.config(bg=Colors.BG_LIGHT)
    
    def create_ui(self):
        """Create main user interface"""
        self.create_header()
        self.create_main_content()
    
    def create_header(self):
        """Create application header"""
        header = Frame(self.root, bg=Colors.HEADER_BG, height=Dimensions.HEADER_HEIGHT)
        header.pack(fill=X)
        header.pack_propagate(False)
        
        header_inner = Frame(header, bg=Colors.HEADER_BG)
        header_inner.place(relx=0.5, rely=0.5, anchor=CENTER)
        
        Label(header_inner, text="🛒",
              font=(Fonts.FAMILY, Fonts.HUGE),
              bg=Colors.HEADER_BG, fg=Colors.HEADER_TEXT).pack(side=LEFT, padx=10)
        
        Label(header_inner, text=Config.SHOP_NAME,
              font=(Fonts.FAMILY, Fonts.XLARGE, Fonts.BOLD),
              bg=Colors.HEADER_BG, fg=Colors.HEADER_TEXT).pack(side=LEFT)
        
        Label(header_inner, text=Config.SHOP_TAGLINE,
              font=(Fonts.FAMILY, Fonts.MEDIUM),
              bg=Colors.HEADER_BG, fg=Colors.BG_LIGHT).pack(side=LEFT, padx=(10, 0))
    
    def create_main_content(self):
        """Create main content area"""
        main = Frame(self.root, bg=Colors.BG_LIGHT)
        main.pack(fill=BOTH, expand=True, padx=Dimensions.PADDING_XLARGE, 
                 pady=Dimensions.PADDING_LARGE)
        
        # Left Panel - Products & Inventory
        self.create_left_panel(main)
        
        # Right Panel - Billing
        self.create_right_panel(main)
        
        # Configure grid
        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(0, weight=1)
    
    def create_left_panel(self, parent):
        """Create left panel with products"""
        left = Frame(parent, bg=Colors.BG_WHITE, relief=SOLID, bd=1)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 15))
        
        # Header
        SectionHeader.create(left, "📦 Available Products", Colors.PRODUCTS_HEADER)
        
        # Products container
        products_frame = Frame(left, bg=Colors.BG_WHITE, height=300)
        products_frame.pack(fill=X, pady=10)
        products_frame.pack_propagate(False)
        
        self.products_container = Frame(products_frame, bg=Colors.BG_WHITE)
        self.products_container.pack(fill=BOTH, expand=True)
        
        # Inventory Management
        self.create_inventory_section(left)
    
    def create_inventory_section(self, parent):
        """Create inventory management section"""
        manage_frame = Frame(parent, bg=Colors.BG_WHITE, relief=SOLID, bd=1)
        manage_frame.pack(fill=X, padx=10, pady=10)
        
        SectionHeader.create(manage_frame, "⚙️ Manage Inventory", Colors.INVENTORY_HEADER)
        
        content = Frame(manage_frame, bg=Colors.BG_WHITE, padx=15, pady=15)
        content.pack(fill=X)
        
        content.columnconfigure(1, weight=1)
        content.columnconfigure(2, weight=1)
        
        # Add Item
        self.create_add_item_row(content, row=0)
        
        # Update Price
        self.create_update_price_row(content, row=1)
        
        # Remove Item
        self.create_remove_item_row(content, row=2)
    
    def create_add_item_row(self, parent, row):
        """Create add item controls"""
        Label(parent, text="➕ Add", font=(Fonts.FAMILY, Fonts.SMALL, Fonts.BOLD),
              bg=Colors.BG_WHITE, fg=Colors.SUCCESS, width=8, anchor=W).grid(
              row=row, column=0, sticky=W, pady=8)
        
        self.add_name_entry = StyledEntry.create(parent, width=18)
        self.add_name_entry.grid(row=row, column=1, padx=5, sticky=EW)
        
        self.add_price_entry = StyledEntry.create(parent, width=10)
        self.add_price_entry.grid(row=row, column=2, padx=5, sticky=EW)
        
        btn = StyledButton.create(parent, "Add Item", self.add_item, 'success', width=12)
        btn.grid(row=row, column=3, padx=(5, 0), sticky=E)
    
    def create_update_price_row(self, parent, row):
        """Create update price controls"""
        Label(parent, text="🔄 Update", font=(Fonts.FAMILY, Fonts.SMALL, Fonts.BOLD),
              bg=Colors.BG_WHITE, fg=Colors.WARNING, width=8, anchor=W).grid(
              row=row, column=0, sticky=W, pady=8)
        
        self.update_name_entry = StyledEntry.create(parent, width=18)
        self.update_name_entry.grid(row=row, column=1, padx=5, sticky=EW)
        
        self.update_price_entry = StyledEntry.create(parent, width=10)
        self.update_price_entry.grid(row=row, column=2, padx=5, sticky=EW)
        
        btn = StyledButton.create(parent, "Update", self.update_price, 'warning', width=12)
        btn.grid(row=row, column=3, padx=(5, 0), sticky=E)
    
    def create_remove_item_row(self, parent, row):
        """Create remove item controls"""
        Label(parent, text="❌ Remove", font=(Fonts.FAMILY, Fonts.SMALL, Fonts.BOLD),
              bg=Colors.BG_WHITE, fg=Colors.DANGER, width=8, anchor=W).grid(
              row=row, column=0, sticky=W, pady=8)
        
        self.remove_name_entry = StyledEntry.create(parent, width=18)
        self.remove_name_entry.grid(row=row, column=1, padx=5, sticky=EW, columnspan=2)
        
        btn = StyledButton.create(parent, "Remove", self.remove_item, 'danger', width=12)
        btn.grid(row=row, column=3, padx=(5, 0), sticky=E)
    
    def create_right_panel(self, parent):
        """Create right panel with billing"""
        right = Frame(parent, bg=Colors.BG_WHITE, relief=SOLID, bd=1)
        right.grid(row=0, column=1, sticky="nsew")
        
        # Header
        SectionHeader.create(right, "🧾 Billing & Receipt", Colors.BILLING_HEADER)
        
        # Customer details
        self.create_customer_section(right)
        
        # Receipt display
        self.create_receipt_section(right)
        
        # Buttons
        self.create_button_section(right)
    
    def create_customer_section(self, parent):
        """Create customer details section"""
        frame = Frame(parent, bg=Colors.BG_WHITE, padx=15, pady=10)
        frame.pack(fill=X)
        
        Label(frame, text="Customer Details",
              font=(Fonts.FAMILY, Fonts.NORMAL, Fonts.BOLD),
              bg=Colors.BG_WHITE, fg=Colors.TEXT_DARK).grid(
              row=0, column=0, columnspan=2, sticky=W, pady=(0, 10))
        
        Label(frame, text="Name:", bg=Colors.BG_WHITE,
              font=(Fonts.FAMILY, Fonts.SMALL)).grid(row=1, column=0, sticky=W, pady=5, padx=(0,10))
        self.customer_entry = StyledEntry.create(frame, width=28)
        self.customer_entry.grid(row=1, column=1, pady=5, sticky=EW)
        
        Label(frame, text="Phone:", bg=Colors.BG_WHITE,
              font=(Fonts.FAMILY, Fonts.SMALL)).grid(row=2, column=0, sticky=W, pady=5, padx=(0,10))
        self.phone_entry = StyledEntry.create(frame, width=28)
        self.phone_entry.grid(row=2, column=1, pady=5, sticky=EW)
        
        Label(frame, text="Payment:", bg=Colors.BG_WHITE,
              font=(Fonts.FAMILY, Fonts.SMALL)).grid(row=3, column=0, sticky=W, pady=5, padx=(0,10))
        self.payment_var = StringVar(value=Config.PAYMENT_METHODS[0])
        payment_menu = ttk.Combobox(frame, textvariable=self.payment_var,
                                    values=Config.PAYMENT_METHODS,
                                    font=(Fonts.FAMILY, Fonts.SMALL),
                                    width=26, state="readonly")
        payment_menu.grid(row=3, column=1, pady=5, sticky=EW)
        
        frame.columnconfigure(1, weight=1)
    
    def create_receipt_section(self, parent):
        """Create receipt display section"""
        receipt_frame = Frame(parent, bg=Colors.BG_GRAY, relief=FLAT)
        receipt_frame.pack(padx=15, pady=10, fill=BOTH, expand=True)
        
        self.receipt_text = Text(receipt_frame,
                                font=(Fonts.MONO_FAMILY, Fonts.SMALL),
                                width=42, height=15, relief=FLAT, bd=0,
                                bg=Colors.BG_WHITE, fg=Colors.TEXT_DARK,
                                padx=15, pady=15, wrap=WORD)
        self.receipt_text.pack(fill=BOTH, expand=True)
        self.receipt_text.config(state=DISABLED)
        
        # Configure text tags
        self.configure_receipt_tags()
    
    def configure_receipt_tags(self):
        """Configure text tags for receipt styling"""
        self.receipt_text.tag_config("header", foreground=Colors.BILLING_HEADER,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("bill_num", foreground=Colors.DANGER,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("customer", foreground=Colors.INFO,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("info", foreground=Colors.TEXT_MEDIUM,
                                    font=(Fonts.MONO_FAMILY, Fonts.XSMALL))
        self.receipt_text.tag_config("date", foreground=Colors.TEXT_MEDIUM,
                                    font=(Fonts.MONO_FAMILY, Fonts.XSMALL))
        self.receipt_text.tag_config("item", foreground=Colors.TEXT_DARK,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("qty", foreground=Colors.TEXT_LIGHT,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL))
        self.receipt_text.tag_config("price", foreground=Colors.SUCCESS,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("subtotal", foreground=Colors.TEXT_DARK,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL))
        self.receipt_text.tag_config("discount", foreground=Colors.DANGER,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL, Fonts.BOLD))
        self.receipt_text.tag_config("gst", foreground=Colors.INFO,
                                    font=(Fonts.MONO_FAMILY, Fonts.SMALL))
        self.receipt_text.tag_config("total", foreground=Colors.SUCCESS,
                                    font=(Fonts.MONO_FAMILY, Fonts.MEDIUM, Fonts.BOLD))
        self.receipt_text.tag_config("footer", foreground=Colors.TEXT_LIGHT,
                                    font=(Fonts.MONO_FAMILY, Fonts.XSMALL, "italic"))
        self.receipt_text.tag_config("line", foreground=Colors.BORDER_LIGHT)
    
    def create_button_section(self, parent):
        """Create action buttons"""
        button_frame = Frame(parent, bg=Colors.BG_WHITE)
        button_frame.pack(fill=X, padx=15, pady=15)
        
        gen_btn = StyledButton.create(button_frame, "🧮 Generate Bill",
                                      self.generate_bill, 'primary')
        gen_btn.config(pady=Dimensions.BUTTON_PADDING_Y)
        gen_btn.pack(fill=X, pady=3)
        
        save_btn = StyledButton.create(button_frame, "💾 Save Receipt",
                                       self.save_receipt, 'success')
        save_btn.config(pady=Dimensions.BUTTON_PADDING_Y)
        save_btn.pack(fill=X, pady=3)
        
        clear_btn = StyledButton.create(button_frame, "🗑️ Clear All",
                                        self.clear_all)
        clear_btn.config(bg=Colors.NEUTRAL, pady=Dimensions.BUTTON_PADDING_Y)
        clear_btn.bind("<Enter>", lambda e: clear_btn.config(bg=Colors.NEUTRAL_HOVER))
        clear_btn.bind("<Leave>", lambda e: clear_btn.config(bg=Colors.NEUTRAL))
        clear_btn.pack(fill=X, pady=3)
    
    # ==================== BUSINESS LOGIC ====================
    
    def load_products(self):
        """Load all products from database"""
        self.quantities.clear()
        for widget in self.products_container.winfo_children():
            widget.destroy()
        
        items = self.db.get_all_items()
        colors = [Colors.BG_WHITE, Colors.BG_GRAY]
        
        for idx, (item, price) in enumerate(items.items()):
            self.quantities[item] = IntVar(value=0)
            ProductCard.create(self.products_container, item, price,
                             self.quantities[item], colors[idx % 2])
    
    def add_item(self):
        """Add new item to inventory"""
        name = self.add_name_entry.get().strip()
        price = self.add_price_entry.get().strip()
        
        if not name or not price:
            messagebox.showwarning("Input Error", "Please enter both name and price!")
            return
        
        try:
            self.db.add_item(name, int(price))
            self.load_products()
            self.add_name_entry.delete(0, END)
            self.add_price_entry.delete(0, END)
            Notification.show(self.root, f"✓ '{name}' added successfully!", 'success')
        except:
            messagebox.showerror("Error", "Price must be a number!")
    
    def remove_item(self):
        """Remove item from inventory"""
        name = self.remove_name_entry.get().strip()
        
        if self.db.remove_item(name):
            self.load_products()
            self.remove_name_entry.delete(0, END)
            Notification.show(self.root, f"✓ '{name}' removed!", 'success')
        else:
            messagebox.showerror("Error", "Item not found!")
    
    def update_price(self):
        """Update item price"""
        name = self.update_name_entry.get().strip()
        new_price = self.update_price_entry.get().strip()
        
        if not name or not new_price:
            messagebox.showwarning("Input Error", "Enter item name and new price!")
            return
        
        try:
            old_price = self.db.update_price(name, int(new_price))
            if old_price:
                self.load_products()
                self.update_name_entry.delete(0, END)
                self.update_price_entry.delete(0, END)
                Notification.show(self.root, f"✓ Price updated: Rs {old_price} → Rs {new_price}", 'success')
            else:
                messagebox.showerror("Error", "Item not found!")
        except:
            messagebox.showerror("Error", "Price must be a number!")
    
    def generate_bill(self):
        """Generate bill and display receipt"""
        try:
            bill_items = []
            total = 0
            
            for item, qty_var in self.quantities.items():
                qty = qty_var.get()
                if qty > 0:
                    price = self.db.items[item]
                    subtotal = price * qty
                    bill_items.append((item, qty, subtotal))
                    total += subtotal
            
            if total == 0:
                messagebox.showwarning("Empty Cart", "Please add items to cart!")
                return
            
            # Calculate discount and GST
            discount, discount_percent = Config.calculate_discount(total)
            after_discount = total - discount
            gst = Config.calculate_gst(after_discount)
            final = after_discount + gst
            
            # Get customer details
            customer = self.customer_entry.get().strip() or "Walk-in Customer"
            phone = self.phone_entry.get().strip() or "N/A"
            payment = self.payment_var.get()
            
            # Generate bill number
            bill_number = self.db.generate_bill_number()
            
            # Display receipt
            self.display_receipt(bill_number, customer, phone, payment,
                               bill_items, total, discount, discount_percent,
                               after_discount, gst, final)
            
            # Save to database
            self.db.save_transaction({
                'bill_number': bill_number,
                'customer': customer,
                'total': final,
                'items': bill_items
            })
            
            Notification.show(self.root, f"✓ Bill generated: {bill_number}", 'success')
            
        except Exception as e:
            messagebox.showerror("Error", f"Error generating bill: {str(e)}")
    
    def display_receipt(self, bill_number, customer, phone, payment,
                       bill_items, total, discount, discount_percent,
                       after_discount, gst, final):
        """Display formatted receipt"""
        self.receipt_text.config(state=NORMAL)
        self.receipt_text.delete(1.0, END)
        self.receipt_text.insert(END, "\n")
        self.receipt_text.insert(END, "    ╔═══════════════════════════════╗\n", "header")
        self.receipt_text.insert(END, "    ║   SUPER SHOP RECEIPT      ║\n", "header")
        self.receipt_text.insert(END, "    ╚═══════════════════════════════╝\n", "header")
        self.receipt_text.insert(END, f"\n    Bill #: {bill_number}\n", "bill_num")
        self.receipt_text.insert(END, f"    Customer: {customer}\n", "customer")
        self.receipt_text.insert(END, f"    Phone: {phone}\n", "info")
        self.receipt_text.insert(END, f"    Payment: {payment}\n", "info")
        self.receipt_text.insert(END, f"    📅 {datetime.now().strftime('%d-%m-%Y')}  ⏰ {datetime.now().strftime('%I:%M %p')}\n\n", "date")
        
        for item, qty, subtotal in bill_items:
            self.receipt_text.insert(END, f"    {item:12} ", "item")
            self.receipt_text.insert(END, f"x {qty:<2}  ", "qty")
            self.receipt_text.insert(END, f"Rs {subtotal}\n", "price")
        
        self.receipt_text.insert(END, "\n    " + "─" * 30 + "\n", "line")
        self.receipt_text.insert(END, f"    Subtotal:         Rs {total}\n", "subtotal")
        if discount > 0:
            self.receipt_text.insert(END, f"    🎁 Discount ({discount_percent}%):   Rs {discount}\n", "discount")
            self.receipt_text.insert(END, f"    After Discount:   Rs {after_discount}\n", "subtotal")
        self.receipt_text.insert(END, f"    GST (18%):        Rs {gst:.2f}\n", "gst")
        self.receipt_text.insert(END, "    " + "═" * 30 + "\n", "line")
        self.receipt_text.insert(END, f"\n    💰 TOTAL:      Rs {final:.2f}\n\n", "total")
        self.receipt_text.insert(END, "    Thank you for shopping with us!\n", "footer")
        self.receipt_text.config(state=DISABLED)
    
    def save_receipt(self):
        """Save receipt to file"""
        content = self.receipt_text.get(1.0, END).strip()
        
        if not content or "Thank you" not in content:
            messagebox.showwarning("Empty", "Generate a bill first!")
            return
        
        try:
            # Extract bill number
            lines = content.split('\n')
            bill_number = "UNKNOWN"
            for line in lines:
                if "Bill #:" in line:
                    bill_number = line.split(":")[-1].strip()
                    break
            
            filename = self.db.save_receipt_to_file(content, bill_number)
            messagebox.showinfo("✅ Saved", f"Receipt saved as:\n{filename}")
            Notification.show(self.root, "✓ Receipt saved successfully!", 'success')
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {str(e)}")
    
    def clear_all(self):
        """Clear all inputs"""
        for qty_var in self.quantities.values():
            qty_var.set(0)
        
        self.receipt_text.config(state=NORMAL)
        self.receipt_text.delete(1.0, END)
        self.receipt_text.config(state=DISABLED)
        
        self.customer_entry.delete(0, END)
        self.phone_entry.delete(0, END)
        self.payment_var.set(Config.PAYMENT_METHODS[0])
        
        Notification.show(self.root, "✓ Cleared successfully!", 'info')

# ==================== MAIN ====================
if __name__ == "__main__":
    root = Tk()
    app = BillingSystem(root)
    root.mainloop()
