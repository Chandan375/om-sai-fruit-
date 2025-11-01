# Testing Guide for Om Sai Fruit Application

## Prerequisites

Before testing, ensure you have:
1. Python 3.8+ installed
2. Flask dependencies installed: `pip3 install -r requirements.txt`
3. Database initialized: `python3 database.py`

## Step-by-Step Testing Instructions

### 1. Start the Backend Server

Open a terminal and run:

```bash
cd /workspace/om-sai-fruit-html
python3 app.py
```

You should see:
```
Default admin user created: fmkpildo@minimax.com
Database initialized successfully!
Starting Om Sai Fruit Backend Server...
Admin credentials: fmkpildo@minimax.com / yLTfFmi8mE
Server running on http://localhost:5000
 * Serving Flask app 'app'
 * Debug mode: on
```

Keep this terminal open. The server must be running for all tests.

### 2. Run Automated API Tests

In a **new terminal**, run:

```bash
cd /workspace/om-sai-fruit-html
python3 test_app.py
```

This will test:
- Health endpoint
- Get products
- Admin login (valid credentials)
- Admin login (invalid credentials)
- Create product
- Update product
- Delete product

Expected output:
```
==============================================================
Om Sai Fruit - End-to-End Testing
==============================================================
...
==============================================================
TEST SUMMARY
==============================================================
Health Check................................ ✓ PASSED
Get Products................................ ✓ PASSED
Admin Login (Valid)......................... ✓ PASSED
Admin Login (Invalid)....................... ✓ PASSED
Create Product.............................. ✓ PASSED
Update Product.............................. ✓ PASSED
Delete Product.............................. ✓ PASSED
==============================================================
Total: 7/7 tests passed
==============================================================

🎉 ALL TESTS PASSED! The application is working correctly.
```

### 3. Test Customer Frontend (index.html)

1. Open `index.html` in your web browser
2. Verify the page loads without errors (check browser console: F12)

**Test Checklist:**

- [ ] Page loads with Om Sai Fruit header
- [ ] "Fresh Fruits & Vegetables Delivered to Your Door" hero section visible
- [ ] Delivery banner shows: "Thakur Complex (Rs20) | Thakur Village (Rs30)..."
- [ ] Two category tabs visible: "Fruits" and "Vegetables"
- [ ] Products load and display (12 products: 6 fruits, 6 vegetables)
- [ ] Cart icon in header (top right)

**Test Adding Products to Cart:**

1. Click "Add to Cart" on Apple product
   - Button should change to quantity controls with +/- buttons
   - Cart badge should show "1"

2. Click + button on Apple
   - Quantity should increase to 2
   - Cart badge should show "2"

3. Click - button on Apple
   - Quantity should decrease to 1
   - Cart badge should show "1"

4. Add Banana to cart
   - Cart badge should show "2" (1 Apple + 1 Banana)

**Test Cart Drawer:**

1. Click cart icon in header
   - Cart drawer should slide in from right
   - Should show 2 items (Apple, Banana)
   - Subtotal should calculate correctly

2. Test delivery area selector
   - Select "Thakur Complex (Rs20)" - delivery charge: Rs20
   - Select "Thakur Village (Rs30)" - delivery charge: Rs30
   - Select "Other Mumbai Areas (Rs50)" - delivery charge: Rs50
   - Total should update correctly

3. Fill customer details:
   - Name: "Test Customer"
   - Phone: "9876543210"
   - Address: "123 Test Street"

4. Click "Order via WhatsApp"
   - Should open WhatsApp Web in new tab
   - Message should contain:
     * Product list with quantities and prices
     * Subtotal
     * Delivery area and charge
     * Total amount
     * Customer details
   - Cart should clear after ordering
   - Cart drawer should close

**Test Category Switching:**

1. Click "Vegetables" tab
   - Should show vegetable products (Tomato, Potato, etc.)
   - Fruits should be hidden

2. Click "Fruits" tab
   - Should show fruit products (Apple, Banana, etc.)
   - Vegetables should be hidden

### 4. Test Admin Frontend (admin.html)

1. Open `admin.html` in your web browser

**Test Login:**

1. Try invalid credentials:
   - Email: "wrong@email.com"
   - Password: "wrongpass"
   - Click "Login"
   - Should show error: "Invalid credentials"

2. Use valid credentials:
   - Email: "fmkpildo@minimax.com"
   - Password: "yLTfFmi8mE"
   - Click "Login"
   - Should redirect to admin dashboard

**Test Admin Dashboard:**

- [ ] Admin header shows "Om Sai Fruit - Admin"
- [ ] Logout button visible in top right
- [ ] "Products" heading with "Add Product" button
- [ ] Products table shows all products (12 default + any added)
- [ ] Table columns: Image, Name, Category, Price, Unit, Available, Actions

**Test Add Product:**

1. Click "Add Product" button
   - Modal should open with form

2. Fill in details:
   - Name: "Pineapple"
   - Category: "Fruits"
   - Price: "80.00"
   - Unit: "1 Kg"
   - Available: ✓ (checked)
   - Click image upload area (optional)

3. Click "Save Product"
   - Modal should close
   - New product should appear in table

**Test Edit Product:**

1. Find the "Pineapple" product in table
2. Click edit icon (pencil)
   - Modal should open with pre-filled data

3. Change price to "85.00"
4. Click "Save Product"
   - Modal should close
   - Price should update in table

**Test Delete Product:**

1. Find the "Pineapple" product
2. Click delete icon (trash)
   - Confirmation dialog should appear

3. Confirm deletion
   - Product should be removed from table

**Test Logout:**

1. Click "Logout" button
   - Should return to login screen

### 5. Test Cart Persistence

1. Open `index.html`
2. Add some products to cart
3. Close the browser tab
4. Reopen `index.html`
5. Check cart - items should still be there (localStorage persistence)

### 6. Mobile Responsive Testing

**Desktop (1920x1080):**
- [ ] Products display in multi-column grid
- [ ] Cart drawer is 480px wide
- [ ] All elements properly spaced

**Tablet (768x1024):**
- [ ] Products display in 2-3 columns
- [ ] Cart drawer adapts to screen
- [ ] Touch targets are adequate

**Mobile (375x667):**
- [ ] Products display in single column
- [ ] Cart drawer is full width
- [ ] All buttons are easily tappable (56px min)
- [ ] Category tabs are touch-friendly
- [ ] Text is readable without zooming

## Common Issues and Solutions

### Issue: Products not loading

**Symptom:** "Loading products..." message persists

**Solution:**
1. Check backend server is running
2. Check browser console for CORS errors
3. Verify API_BASE_URL in `main.js` matches backend URL

### Issue: Admin login fails

**Symptom:** "Invalid credentials" even with correct password

**Solution:**
1. Check backend logs for errors
2. Verify database was initialized: `ls omsai_fruit.db`
3. Reinitialize database: `python3 database.py`

### Issue: Cart doesn't persist

**Symptom:** Cart empties on page reload

**Solution:**
1. Check browser console for localStorage errors
2. Ensure localStorage is enabled in browser settings
3. Try a different browser

### Issue: WhatsApp button doesn't work

**Symptom:** Nothing happens when clicking "Order via WhatsApp"

**Solution:**
1. Fill in all customer details (name, phone, address)
2. Check if popup blocker is preventing new tab
3. Verify cart has items in it

## Expected API Responses

### GET /api/health
```json
{
  "status": "healthy",
  "message": "Om Sai Fruit API is running"
}
```

### GET /api/products
```json
{
  "success": true,
  "products": [
    {
      "id": "uuid-here",
      "name": "Apple",
      "category": "fruits",
      "price": 120.0,
      "unit": "1 Kg",
      "image_url": null,
      "daily_availability": true,
      "created_at": "2025-11-01T...",
      "updated_at": "2025-11-01T..."
    },
    ...
  ]
}
```

### POST /api/admin/login
```json
{
  "success": true,
  "message": "Login successful",
  "user": {
    "id": "uuid-here",
    "email": "fmkpildo@minimax.com",
    "created_at": "2025-11-01T..."
  }
}
```

## Testing Checklist Summary

Backend API:
- [x] Health endpoint working
- [x] Get products working
- [x] Admin login working
- [x] Create product working
- [x] Update product working
- [x] Delete product working

Customer Frontend:
- [ ] Page loads without errors
- [ ] Products display correctly
- [ ] Add to cart works
- [ ] Quantity controls work
- [ ] Cart drawer opens/closes
- [ ] Delivery area selector works
- [ ] Total calculation correct
- [ ] WhatsApp integration works
- [ ] Cart persists on reload
- [ ] Category tabs work

Admin Frontend:
- [ ] Login page loads
- [ ] Invalid login rejected
- [ ] Valid login succeeds
- [ ] Products table displays
- [ ] Add product works
- [ ] Edit product works
- [ ] Delete product works
- [ ] Image upload works
- [ ] Logout works

Mobile:
- [ ] Responsive on phone (375px)
- [ ] Responsive on tablet (768px)
- [ ] Touch targets adequate
- [ ] No horizontal scroll

## Performance Testing

1. **Load Time:**
   - index.html should load < 2 seconds
   - Products API call < 1 second

2. **Interactions:**
   - Cart operations should be instant
   - Product filtering should be instant
   - Admin operations < 1 second

## Security Testing

1. **Admin Access:**
   - Cannot access admin panel without login
   - Invalid credentials are rejected
   - Password is hashed in database (SHA256)

2. **API Security:**
   - CORS is configured for cross-origin requests
   - No sensitive data exposed in responses

## Success Criteria

The application passes testing if:
1. All automated API tests pass (7/7)
2. All customer frontend features work
3. All admin frontend features work
4. Mobile responsive design works
5. No errors in browser console
6. Cart persists across page reloads
7. WhatsApp ordering generates correct message

## Next Steps After Testing

If all tests pass:
1. Application is ready for deployment
2. Deploy frontend to GitHub Pages or static hosting
3. Deploy backend to Heroku, Railway, or similar
4. Update API_BASE_URL in JavaScript files to production URL
5. Add SSL certificate for production
6. Consider additional security measures

If tests fail:
1. Review error messages in browser console
2. Check backend server logs
3. Verify all dependencies installed
4. Consult "Common Issues and Solutions" section
5. Check database file exists and is writable
