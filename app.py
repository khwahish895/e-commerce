from flask import Flask, render_template, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'

DB_FILE = 'products.db'

# Create DB if it doesn't exist
if not os.path.exists(DB_FILE):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            price REAL,
            image TEXT,
            description TEXT
        )
    ''')
    products = [
        ('Laptop', 50000, 'laptop.jpg', 'High performance laptop for work and gaming.'),
        ('Smartphone', 20000, 'phone.jpg', 'Latest model smartphone with amazing camera.'),
        ('Headphones', 2000, 'headphones.jpg', 'Wireless headphones with noise cancellation.'),
        ('Smartwatch', 5000, 'smartwatch.jpg', 'Track your fitness and notifications.'),
        ('Camera', 30000, 'camera.jpg', 'Digital camera for photography enthusiasts.')
    ]
    c.executemany("INSERT INTO products (name, price, image, description) VALUES (?, ?, ?, ?)", products)
    conn.commit()
    conn.close()

# Home page
@app.route('/')
def index():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    products = c.fetchall()
    conn.close()
    return render_template('index.html', products=products)

# Product detail page
@app.route('/product/<int:product_id>')
def product_detail(product_id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT * FROM products WHERE id=?", (product_id,))
    product = c.fetchone()
    conn.close()
    if product:
        return render_template('product.html', product=product)
    else:
        return "Product not found"

# Add to cart
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    if 'cart' not in session:
        session['cart'] = []
    session['cart'].append(product_id)
    session.modified = True  # Important fix
    return redirect(url_for('cart'))

# Cart page
@app.route('/cart')
def cart():
    if 'cart' not in session or not session['cart']:
        return render_template('cart.html', products=[], total=0)
    
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    products_in_cart = []
    total = 0
    for pid in session['cart']:
        c.execute("SELECT * FROM products WHERE id=?", (pid,))
        product = c.fetchone()
        if product:
            products_in_cart.append(product)
            total += product[2]
    conn.close()
    return render_template('cart.html', products=products_in_cart, total=total)

# Checkout page
@app.route('/checkout', methods=['GET','POST'])
def checkout():
    if 'cart' in session:
        session['cart'] = []  # clear cart
        session.modified = True
    return render_template('checkout.html', message="Payment successful! Thank you for your order.")

if __name__ == '__main__':
    app.run(debug=True)
