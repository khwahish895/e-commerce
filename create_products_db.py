import sqlite3
import os

# Ensure the database folder exists
db_file = 'products.db'

# Remove existing DB if you want fresh start
if os.path.exists(db_file):
    os.remove(db_file)

conn = sqlite3.connect(db_file)
c = conn.cursor()

# Create products table with description
c.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    image TEXT,
    description TEXT
)
''')

# Prepopulate products
products = [
    ('Laptop', 50000, 'laptop.jfif', 'High performance laptop for work and gaming.'),
    ('Smartphone', 20000, 'phone.jfif', 'Latest model smartphone with amazing camera.'),
    ('Headphones', 2000, 'headphones.jpg', 'Wireless headphones with noise cancellation.'),
    ('Smartwatch', 5000, 'smartwatch.jfif', 'Track your fitness and notifications.'),
    ('Camera', 30000, 'camera.jpg', 'Digital camera for photography enthusiasts.')
]

c.executemany("INSERT INTO products (name, price, image, description) VALUES (?, ?, ?, ?)", products)

conn.commit()
conn.close()

print("products.db created and populated with sample products!")
