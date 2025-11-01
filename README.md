# Om Sai Fruit - Fresh Fruits & Vegetables Delivery

A complete web application for ordering fresh fruits and vegetables with 1-hour delivery in Mumbai. Built with vanilla HTML/CSS/JavaScript frontend and Python Flask backend.

## Features

### Customer Features
- Browse fresh fruits and vegetables by category
- Add products to cart with quantity controls
- Shopping cart with localStorage persistence
- Multiple delivery areas with different charges
  - Thakur Complex: Rs20
  - Thakur Village: Rs30
  - Other Mumbai Areas: Rs50
- WhatsApp ordering integration
- Mobile-responsive design
- Unit selector: 1 Kg, 1 Dozen, 1 Box, 1 Bundle

### Admin Features
- Secure admin login system
- Product management (Create, Read, Update, Delete)
- Image upload for products
- Category management (Fruits/Vegetables)
- Daily availability toggle
- Price and unit management

## Technology Stack

**Frontend:**
- HTML5
- CSS3 (with CSS Variables for theming)
- Vanilla JavaScript (ES6+)
- No build tools required

**Backend:**
- Python 3.8+
- Flask web framework
- SQLite database
- Flask-CORS for cross-origin requests

## File Structure

```
om-sai-fruit-html/
├── index.html              # Main customer page
├── admin.html             # Admin panel page
├── style.css              # Main CSS styles
├── admin.css              # Admin panel styles
├── main.js                # Customer-side JavaScript
├── admin.js               # Admin functionality
├── cart.js                # Cart operations
├── app.py                 # Python Flask backend
├── database.py            # Database models and setup
├── config.py              # App configuration
├── requirements.txt       # Python dependencies
└── README.md              # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Step 1: Install Python Dependencies

```bash
cd om-sai-fruit-html
pip install -r requirements.txt
```

### Step 2: Initialize Database

The database will be automatically initialized when you first run the backend:

```bash
python database.py
```

This creates:
- SQLite database file: `omsai_fruit.db`
- Products table
- Admin users table
- Default admin user

### Step 3: Start the Backend Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

You should see:
```
Starting Om Sai Fruit Backend Server...
Admin credentials: fmkpildo@minimax.com / yLTfFmi8mE
Server running on http://localhost:5000
```

### Step 4: Open the Frontend

Open `index.html` in your web browser:
- **Option 1:** Double-click `index.html` (for local testing)
- **Option 2:** Use a local web server:
  ```bash
  python -m http.server 8000
  ```
  Then visit `http://localhost:8000`

## Usage

### Customer Interface

1. **Browse Products:**
   - Visit `index.html` in your browser
   - Switch between Fruits and Vegetables tabs
   - View available products with prices and units

2. **Add to Cart:**
   - Click "Add to Cart" on any product
   - Adjust quantities using +/- buttons
   - Cart persists in browser localStorage

3. **Place Order:**
   - Click the cart icon in the header
   - Review your items
   - Select delivery area
   - Fill in customer details (name, phone, address)
   - Click "Order via WhatsApp" to send order

### Admin Panel

1. **Login:**
   - Visit `admin.html` in your browser
   - Default credentials:
     - Email: `fmkpildo@minimax.com`
     - Password: `yLTfFmi8mE`

2. **Manage Products:**
   - View all products in a table
   - Click "Add Product" to create new product
   - Click edit icon to modify existing product
   - Click delete icon to remove product
   - Upload product images (max 5MB)
   - Set availability status
   - Choose unit (1 Kg, 1 Dozen, 1 Box, 1 Bundle)

## API Endpoints

### Products
- `GET /api/products` - Get all available products
- `GET /api/products?all=true` - Get all products (including unavailable)
- `GET /api/products/:id` - Get single product
- `POST /api/products` - Create new product (multipart/form-data)
- `PUT /api/products/:id` - Update product (multipart/form-data)
- `DELETE /api/products/:id` - Delete product

### Admin
- `POST /api/admin/login` - Admin login (JSON body: email, password)

### Health
- `GET /api/health` - Server health check

## Configuration

Edit `config.py` to customize:
- WhatsApp number
- Delivery charges
- Upload folder location
- File size limits
- Admin credentials

## Deployment

### Frontend Deployment (GitHub Pages)
1. Push all HTML/CSS/JS files to GitHub repository
2. Enable GitHub Pages in repository settings
3. Update `API_BASE_URL` in `main.js` and `admin.js` to point to your deployed backend

### Backend Deployment (Heroku, Railway, PythonAnywhere, etc.)

**For Heroku:**
1. Create `Procfile`:
   ```
   web: python app.py
   ```
2. Deploy using Heroku CLI or GitHub integration
3. Update frontend API_BASE_URL to Heroku app URL

**For Railway:**
1. Connect GitHub repository
2. Railway auto-detects Python app
3. Update frontend API_BASE_URL to Railway URL

**Important:** Remember to update CORS settings in `app.py` for production domains.

## Browser Compatibility

- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile browsers: Optimized for touch interactions

## Development

### Adding New Products via Admin Panel
1. Login to admin panel
2. Click "Add Product"
3. Fill in all fields
4. Upload image (optional but recommended)
5. Set availability status
6. Click "Save Product"

### Testing WhatsApp Integration
- WhatsApp ordering opens in new tab
- Order details are pre-filled in message
- Requires WhatsApp Web or WhatsApp Desktop
- Mobile devices use WhatsApp app directly

## Troubleshooting

**Backend not connecting:**
- Ensure Flask server is running on port 5000
- Check CORS settings in `app.py`
- Verify `API_BASE_URL` in JavaScript files

**Images not loading:**
- Check `uploads/` folder exists
- Verify file permissions
- Ensure file size is under 5MB
- Use supported formats: PNG, JPG, JPEG, GIF, WEBP

**Cart not persisting:**
- Check browser localStorage is enabled
- Clear browser cache if cart behaves unexpectedly

**Admin login fails:**
- Verify database is initialized
- Check admin credentials in database
- Use default credentials: fmkpildo@minimax.com / yLTfFmi8mE

## Security Notes

- Change default admin password in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement rate limiting for API endpoints
- Sanitize user inputs
- Use secure password hashing (SHA256 currently used)

## License

Copyright 2025 Om Sai Fruit. All rights reserved.

## Contact

WhatsApp: 9892779843

---

**Built with vanilla web technologies for simplicity and ease of deployment**
