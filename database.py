"""
Database models and setup for Om Sai Fruit
"""
import sqlite3
import os
from datetime import datetime
import hashlib
import uuid

DATABASE_PATH = 'omsai_fruit.db'

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL CHECK(category IN ('fruits', 'vegetables')),
            price REAL NOT NULL,
            unit TEXT NOT NULL,
            image_url TEXT,
            daily_availability INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    ''')
    
    # Admin users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS admin_users (
            id TEXT PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    
    # Create default admin user if not exists
    create_default_admin(conn)
    
    conn.close()
    print("Database initialized successfully!")

def create_default_admin(conn):
    """Create default admin user: fmkpildo@minimax.com / yLTfFmi8mE"""
    cursor = conn.cursor()
    
    email = 'fmkpildo@minimax.com'
    password = 'yLTfFmi8mE'
    
    # Check if admin already exists
    cursor.execute('SELECT id FROM admin_users WHERE email = ?', (email,))
    if cursor.fetchone():
        print(f"Admin user {email} already exists")
        return
    
    # Create new admin
    user_id = str(uuid.uuid4())
    password_hash = hash_password(password)
    created_at = datetime.now().isoformat()
    
    cursor.execute('''
        INSERT INTO admin_users (id, email, password_hash, created_at)
        VALUES (?, ?, ?, ?)
    ''', (user_id, email, password_hash, created_at))
    
    conn.commit()
    print(f"Default admin user created: {email}")

def hash_password(password):
    """Hash a password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, password_hash):
    """Verify a password against its hash"""
    return hash_password(password) == password_hash

# Product CRUD operations
def create_product(name, category, price, unit, image_url=None, daily_availability=True):
    """Create a new product"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    product_id = str(uuid.uuid4())
    now = datetime.now().isoformat()
    
    cursor.execute('''
        INSERT INTO products (id, name, category, price, unit, image_url, daily_availability, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (product_id, name, category, price, unit, image_url, int(daily_availability), now, now))
    
    conn.commit()
    conn.close()
    
    return product_id

def get_all_products(available_only=False):
    """Get all products"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if available_only:
        cursor.execute('SELECT * FROM products WHERE daily_availability = 1 ORDER BY name')
    else:
        cursor.execute('SELECT * FROM products ORDER BY created_at DESC')
    
    products = []
    for row in cursor.fetchall():
        products.append({
            'id': row['id'],
            'name': row['name'],
            'category': row['category'],
            'price': row['price'],
            'unit': row['unit'],
            'image_url': row['image_url'],
            'daily_availability': bool(row['daily_availability']),
            'created_at': row['created_at'],
            'updated_at': row['updated_at']
        })
    
    conn.close()
    return products

def get_product_by_id(product_id):
    """Get a product by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    row = cursor.fetchone()
    
    conn.close()
    
    if row:
        return {
            'id': row['id'],
            'name': row['name'],
            'category': row['category'],
            'price': row['price'],
            'unit': row['unit'],
            'image_url': row['image_url'],
            'daily_availability': bool(row['daily_availability']),
            'created_at': row['created_at'],
            'updated_at': row['updated_at']
        }
    return None

def update_product(product_id, name=None, category=None, price=None, unit=None, image_url=None, daily_availability=None):
    """Update a product"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get current product
    cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    
    if not product:
        conn.close()
        return False
    
    # Update fields
    updated_name = name if name is not None else product['name']
    updated_category = category if category is not None else product['category']
    updated_price = price if price is not None else product['price']
    updated_unit = unit if unit is not None else product['unit']
    updated_image_url = image_url if image_url is not None else product['image_url']
    updated_availability = int(daily_availability) if daily_availability is not None else product['daily_availability']
    updated_at = datetime.now().isoformat()
    
    cursor.execute('''
        UPDATE products 
        SET name = ?, category = ?, price = ?, unit = ?, image_url = ?, daily_availability = ?, updated_at = ?
        WHERE id = ?
    ''', (updated_name, updated_category, updated_price, updated_unit, updated_image_url, updated_availability, updated_at, product_id))
    
    conn.commit()
    conn.close()
    
    return True

def delete_product(product_id):
    """Delete a product"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
    
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    
    return deleted

# Admin user operations
def verify_admin(email, password):
    """Verify admin credentials"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM admin_users WHERE email = ?', (email,))
    user = cursor.fetchone()
    
    conn.close()
    
    if user and verify_password(password, user['password_hash']):
        return {
            'id': user['id'],
            'email': user['email'],
            'created_at': user['created_at']
        }
    return None

if __name__ == '__main__':
    # Initialize database when run directly
    init_db()
