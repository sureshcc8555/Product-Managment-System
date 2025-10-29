"""
Product Manager
---------------
product_manager.py
Handles adding, updating, removing, and listing products.
"""

from product import Product
from exceptions import DuplicateProductError, ProductNotFoundError

class ProductManager:
    def __init__(self):
        self.products = {}

    def add_product(self, product):
        """
        Add a new product to the system.
        Hint: Check if product ID already exists → raise DuplicateProductError.
        """
        if product.product_id in self.products:
            raise DuplicateProductError(f"Product with ID {product.product_id} already exists")
        self.products[product.product_id] = product

    def update_product(self, product_id, name=None, price=None, category=None):
        """
        Update product details by ID.
        Hint: Check if product exists before updating.
        """
        if product_id not in self.products:
            raise ProductNotFoundError(f"Product with ID {product_id} not found")
        product = self.products[product_id]
        if name is not None:
            product.update_name(name)
        if price is not None:
            product.update_price(price)
        if category is not None:
            product.category = category

    def remove_product(self, product_id):
        """
        Remove a product by ID.
        Hint: Raise ProductNotFoundError if not present.
        """
        if product_id not in self.products:
            raise ProductNotFoundError(f"Product with ID {product_id} not found")
        del self.products[product_id]

    def list_products(self):
        """
        Print all products in the system.
        """
        if not self.products:
            print("No products available.")
            return []
        return list(self.products.values())