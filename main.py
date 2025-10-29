"""
Main Program
------------
main.py
Menu-driven interface for the Product Management System.
"""

from product import Product
from category import Category
from product_manager import ProductManager
from report import Report
from exceptions import DuplicateProductError, ProductNotFoundError

def main():
    product_manager = ProductManager()
    report = Report()

    while True:
        print("\n--- Product Management System ---")
        print("1. Add Product")
        print("2. Update Product")
        print("3. Remove Product")
        print("4. List Products")
        print("5. Generate Report")
        print("6. Report by Category")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                product_id = int(input("Enter product ID: "))
                name = input("Enter product name: ")
                price = float(input("Enter product price: "))
                category_id = int(input("Enter category ID: "))
                category_name = input("Enter category name: ")
                category = Category(category_id, category_name)
                product = Product(product_id, name, price, category)
                product_manager.add_product(product)
                print("Product added successfully.")
            except DuplicateProductError as e:
                print(f"Error: {e}")
            except ValueError as e:
                print(f"Error: Invalid input - {e}")

        elif choice == "2":
            try:
                product_id = int(input("Enter product ID to update: "))
                name = input("Enter new name (or press Enter to skip): ")
                price_input = input("Enter new price (or press Enter to skip): ")
                price = float(price_input) if price_input else None
                category_name = input("Enter new category name (or press Enter to skip): ")
                category = Category(product_id, category_name) if category_name else None
                product_manager.update_product(
                    product_id,
                    name=name if name else None,
                    price=price,
                    category=category
                )
                print("Product updated successfully.")
            except ProductNotFoundError as e:
                print(f"Error: {e}")
            except ValueError as e:
                print(f"Error: Invalid input - {e}")

        elif choice == "3":
            try:
                product_id = int(input("Enter product ID to remove: "))
                product_manager.remove_product(product_id)
                print("Product removed successfully.")
            except ProductNotFoundError as e:
                print(f"Error: {e}")
            except ValueError:
                print("Error: Invalid product ID")

        elif choice == "4":
            product_manager.list_products()

        elif choice == "5":
            report.generate_report(product_manager)

        elif choice == "6":
            report.report_by_category(product_manager)

        elif choice == "7":
            print("Exiting system.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()