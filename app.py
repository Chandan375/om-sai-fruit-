"""
Flask Backend API for Om Sai Fruit
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
import base64
import uuid
from database import (
    init_db, 
    create_product, 
    get_all_products, 
    get_product_by_id,
    update_product, 
    delete_product, 
    verify_admin
)

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file):
    """Save uploaded file and return URL"""
    if file and allowed_file(file.filename):
        # Generate unique filename
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f"{uuid.uuid4()}.{ext}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        file.save(filepath)
        return f'/uploads/{filename}'
    return None

@app.route('/uploads/<filename>')
def serve_upload(filename):
    """Serve uploaded files"""
    from flask import send_from_directory
    return send_from_directory(UPLOAD_FOLDER, filename)

# API Routes

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    try:
        all_products = request.args.get('all', 'false').lower() == 'true'
        products = get_all_products(available_only=not all_products)
        return jsonify({'success': True, 'products': products})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get a single product"""
    try:
        product = get_product_by_id(product_id)
        if product:
            return jsonify({'success': True, 'product': product})
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/products', methods=['POST'])
def add_product():
    """Add a new product"""
    try:
        # Handle multipart form data
        name = request.form.get('name')
        category = request.form.get('category')
        price = float(request.form.get('price'))
        unit = request.form.get('unit')
        daily_availability = request.form.get('daily_availability', 'true').lower() == 'true'
        
        # Handle image upload
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file.filename:
                image_url = save_uploaded_file(file)
        
        # Validate required fields
        if not all([name, category, price, unit]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Create product
        product_id = create_product(name, category, price, unit, image_url, daily_availability)
        
        return jsonify({
            'success': True, 
            'message': 'Product created successfully',
            'product_id': product_id
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['PUT'])
def edit_product(product_id):
    """Update a product"""
    try:
        # Get current product
        product = get_product_by_id(product_id)
        if not product:
            return jsonify({'success': False, 'message': 'Product not found'}), 404
        
        # Handle multipart form data
        name = request.form.get('name')
        category = request.form.get('category')
        price = request.form.get('price')
        unit = request.form.get('unit')
        daily_availability_str = request.form.get('daily_availability')
        
        # Convert types
        if price:
            price = float(price)
        
        daily_availability = None
        if daily_availability_str:
            daily_availability = daily_availability_str.lower() == 'true'
        
        # Handle image upload
        image_url = None
        if 'image' in request.files:
            file = request.files['image']
            if file.filename:
                image_url = save_uploaded_file(file)
        elif 'existing_image_url' in request.form:
            image_url = request.form.get('existing_image_url')
        
        # Update product
        success = update_product(
            product_id, 
            name=name, 
            category=category, 
            price=price, 
            unit=unit, 
            image_url=image_url,
            daily_availability=daily_availability
        )
        
        if success:
            return jsonify({'success': True, 'message': 'Product updated successfully'})
        return jsonify({'success': False, 'message': 'Failed to update product'}), 500
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/products/<product_id>', methods=['DELETE'])
def remove_product(product_id):
    """Delete a product"""
    try:
        success = delete_product(product_id)
        if success:
            return jsonify({'success': True, 'message': 'Product deleted successfully'})
        return jsonify({'success': False, 'message': 'Product not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    """Admin login"""
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'success': False, 'message': 'Email and password required'}), 400
        
        user = verify_admin(email, password)
        if user:
            return jsonify({
                'success': True, 
                'message': 'Login successful',
                'user': user
            })
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Om Sai Fruit API is running'})

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run the application
    print("Starting Om Sai Fruit Backend Server...")
    print("Admin credentials: fmkpildo@minimax.com / yLTfFmi8mE")
    print("Server running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
