"""
Configuration settings for Om Sai Fruit application
"""
import os

# Flask Configuration
SECRET_KEY = os.environ.get('SECRET_KEY', 'om-sai-fruit-secret-key-2025')
DEBUG = True

# Database Configuration
DATABASE_PATH = 'omsai_fruit.db'

# File Upload Configuration
UPLOAD_FOLDER = 'uploads'
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# WhatsApp Configuration
WHATSAPP_NUMBER = '9892779843'

# Delivery Configuration
DELIVERY_CHARGES = {
    'thakur-complex': 20,
    'thakur-village': 30,
    'other': 50
}

# Admin Configuration
DEFAULT_ADMIN_EMAIL = 'fmkpildo@minimax.com'
DEFAULT_ADMIN_PASSWORD = 'yLTfFmi8mE'
