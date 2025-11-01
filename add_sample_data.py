"""
Add sample products to the database
"""
from database import create_product

# Sample fruits
fruits = [
    ('Apple', 'fruits', 120.00, '1 Kg', None, True),
    ('Banana', 'fruits', 60.00, '1 Dozen', None, True),
    ('Orange', 'fruits', 80.00, '1 Kg', None, True),
    ('Mango', 'fruits', 150.00, '1 Kg', None, True),
    ('Grapes', 'fruits', 100.00, '1 Kg', None, True),
    ('Watermelon', 'fruits', 40.00, '1 Kg', None, True),
]

# Sample vegetables
vegetables = [
    ('Tomato', 'vegetables', 40.00, '1 Kg', None, True),
    ('Potato', 'vegetables', 30.00, '1 Kg', None, True),
    ('Onion', 'vegetables', 35.00, '1 Kg', None, True),
    ('Carrot', 'vegetables', 50.00, '1 Kg', None, True),
    ('Cabbage', 'vegetables', 25.00, '1 Kg', None, True),
    ('Spinach', 'vegetables', 30.00, '1 Bundle', None, True),
]

def add_sample_products():
    print("Adding sample products...")
    
    for name, category, price, unit, image_url, availability in fruits + vegetables:
        product_id = create_product(name, category, price, unit, image_url, availability)
        print(f"Added: {name} (ID: {product_id})")
    
    print(f"\nTotal products added: {len(fruits) + len(vegetables)}")
    print("Sample products added successfully!")

if __name__ == '__main__':
    add_sample_products()
