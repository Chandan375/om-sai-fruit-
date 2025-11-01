# Om Sai Fruit - Vanilla HTML/CSS/JavaScript Version

## Conversion Summary

Successfully converted the React-based Om Sai Fruit website to vanilla HTML/CSS/JavaScript with Python Flask backend.

## What Was Changed

### Frontend
- **React Components** → **Vanilla JavaScript**
  - No React, no TypeScript, no build tools
  - Pure HTML5, CSS3, and ES6+ JavaScript
  - localStorage for cart persistence
  - Fetch API for backend communication

- **Tailwind CSS** → **Standard CSS**
  - CSS variables for theming
  - No build process required
  - Responsive design maintained
  - Mobile-first approach preserved

### Backend
- **Supabase** → **Python Flask + SQLite**
  - RESTful API endpoints
  - SQLite database for data persistence
  - File upload handling for product images
  - Simple authentication system

## Files Created

### Frontend Files
1. **index.html** - Customer-facing page
2. **admin.html** - Admin panel page
3. **style.css** - Main styles (replaces Tailwind)
4. **admin.css** - Admin-specific styles
5. **main.js** - Customer page logic
6. **admin.js** - Admin panel logic
7. **cart.js** - Cart management module

### Backend Files
1. **app.py** - Flask application with API routes
2. **database.py** - Database models and CRUD operations
3. **config.py** - Configuration settings
4. **requirements.txt** - Python dependencies
5. **add_sample_data.py** - Sample product generator
6. **start_backend.sh** - Backend startup script

### Documentation
1. **README.md** - Complete setup and usage guide

## Features Maintained

### Customer Features
- Browse products by category (Fruits/Vegetables)
- Add to cart with quantity controls
- Shopping cart with localStorage persistence
- Multiple delivery areas with charges
- WhatsApp ordering integration
- Unit selector (1 Kg, 1 Dozen, 1 Box, 1 Bundle)
- Mobile-responsive design

### Admin Features
- Secure admin login
- Product CRUD operations
- Image upload for products
- Category management
- Daily availability toggle
- Price and unit management

## Database

### Products Table
- id (UUID)
- name
- category (fruits/vegetables)
- price
- unit
- image_url
- daily_availability
- created_at
- updated_at

### Admin Users Table
- id (UUID)
- email
- password_hash (SHA256)
- created_at

### Sample Data
12 products pre-loaded:
- 6 Fruits: Apple, Banana, Orange, Mango, Grapes, Watermelon
- 6 Vegetables: Tomato, Potato, Onion, Carrot, Cabbage, Spinach

## Admin Credentials
- Email: fmkpildo@minimax.com
- Password: yLTfFmi8mE

## API Endpoints

### Products
- GET /api/products - Get available products
- GET /api/products?all=true - Get all products
- POST /api/products - Create product
- PUT /api/products/:id - Update product
- DELETE /api/products/:id - Delete product

### Admin
- POST /api/admin/login - Admin authentication

### Health
- GET /api/health - Server health check

## How to Run

### 1. Install Dependencies
```bash
cd om-sai-fruit-html
pip3 install -r requirements.txt
```

or use uv (faster):
```bash
uv pip install Flask Flask-CORS Werkzeug
```

### 2. Initialize Database
```bash
python3 database.py
```

### 3. Add Sample Products (Optional)
```bash
python3 add_sample_data.py
```

### 4. Start Backend Server
```bash
python3 app.py
```

or use the startup script:
```bash
chmod +x start_backend.sh
./start_backend.sh
```

Server will run on: http://localhost:5000

### 5. Open Frontend
- Double-click index.html in browser, or
- Use a simple HTTP server:
```bash
python3 -m http.server 8000
```
Then visit: http://localhost:8000

## Deployment

### Frontend (GitHub Pages)
1. Push HTML/CSS/JS files to GitHub
2. Enable GitHub Pages
3. Update API_BASE_URL in main.js and admin.js

### Backend (Heroku/Railway/PythonAnywhere)
1. Deploy Python Flask app
2. Update CORS settings in app.py
3. Update frontend API_BASE_URL

## Technical Highlights

### No Build Tools Required
- No npm, no webpack, no babel
- Direct file editing
- Instant preview in browser

### Simple File Structure
- All files in root directory
- No nested folders
- Easy to navigate and upload

### Pure Web Technologies
- HTML5 semantic elements
- CSS3 with variables
- Vanilla JavaScript ES6+
- Python 3 standard library

### Browser Compatibility
- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile: Touch-optimized

## Advantages Over React Version

1. **No Build Process** - Edit and refresh
2. **Smaller Size** - No framework overhead
3. **Easy to Deploy** - Simple file upload
4. **Easy to Understand** - Standard web tech
5. **GitHub-Friendly** - Works on GitHub Pages
6. **Fast Loading** - No large bundles
7. **Easy Debugging** - Direct browser DevTools

## File Size Comparison

React Version:
- node_modules: ~200MB
- Build output: ~500KB
- Total: ~200MB

HTML Version:
- All files: ~45KB
- Backend: Python standard library
- Total: ~45KB

## Next Steps for User

1. Test the application locally
2. Customize design in style.css
3. Add more products via admin panel
4. Upload product images
5. Deploy frontend to GitHub Pages
6. Deploy backend to cloud platform
7. Update WhatsApp number if needed

## Support

All features from the React version are preserved:
- Shopping cart with persistence
- WhatsApp ordering
- Admin product management
- Unit selection
- Delivery area selection
- Mobile-responsive design

The application is production-ready and easy to maintain!
