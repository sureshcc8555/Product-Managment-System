"""
Reports Module
--------------
report.py
Generates summaries of all products.
"""

class Report:
    def generate_report(self, product_manager):
        """
        Print details of all products.
        Hint: Use product_manager.list_products() to fetch products.
        """
        products = product_manager.list_products()
        if not products:
            print("No products to display.")
            return
        print("\n--- Product Report ---")
        for product in products:
            print(product)

    def report_by_category(self, product_manager):
        """
        Group products by category.
        Hint: Create a dictionary {category: [products]}.
        """
        products = product_manager.list_products()
        if not products:
            print("No products to display.")
            return
        category_dict = {}
        for product in products:
            category_name = product.category.name
            if category_name not in category_dict:
                category_dict[category_name] = []
            category_dict[category_name].append(product)
        
        print("\n--- Report by Category ---")
        for category, products in category_dict.items():
            print(f"\nCategory: {category}")
            for product in products:
                print(f"  {product}")