"""
Custom Exceptions
-----------------
exceptions.py
Handles business rule errors.
"""

class DuplicateProductError(Exception):
    """Raised when trying to add a product with an existing ID."""
    pass

class ProductNotFoundError(Exception):
    """Raised when trying to access a product that doesn’t exist."""
    pass