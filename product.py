"""
Product Class
-------------
product.py
Represents a product in the system.
"""

class Product:
    def __init__(self, product_id, name, price, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.category = category

    def update_price(self, new_price):
        """
        Update the price of the product.
        Hint: Ensure new_price is not negative.
        """
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        self.price = new_price

    def update_name(self, new_name):
        """
        Update the name of the product.
        """
        if not new_name.strip():
            raise ValueError("Name cannot be empty")
        self.name = new_name

    def __str__(self):
        """
        Return product details as string.
        Example: "ID: 101 | Name: Laptop | Category: Electronics | Price: 55000"
        """
        return f"ID: {self.product_id} | Name: {self.name} | Category: {self.category.name} | Price: {self.price}"