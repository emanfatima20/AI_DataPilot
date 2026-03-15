import sqlite3

# Create connection and database
conn = sqlite3.connect("business_database.db")
cur = conn.cursor()

# Enable foreign key support
cur.execute("PRAGMA foreign_keys = ON;")

# ---- Create Tables ----

cur.execute("""
CREATE TABLE IF NOT EXISTS Customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    order_date TEXT NOT NULL,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS OrderItems (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    FOREIGN KEY (order_id) REFERENCES Orders(order_id),
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);
""")

# ---- Insert Sample Data ----

customers = [
    ("Ali", "Khan", "ali.khan@example.com", "03121234567"),
    ("Zara", "Hussain", "zara.h@example.com", "03001234567"),
    ("Bilal", "Ahmed", "bilal.a@example.com", "03221234567"),
    ("Sara", "Raza", "sara.r@example.com", "03331234567"),
    ("Ahmed", "Yousaf", "ahmed.y@example.com", "03441234567")
]
cur.executemany("INSERT INTO Customers (first_name, last_name, email, phone) VALUES (?, ?, ?, ?)", customers)

categories = [
    ("Electronics", "Devices and gadgets"),
    ("Clothing", "Apparel and accessories"),
    ("Home & Kitchen", "Household essentials"),
    ("Sports", "Sporting goods"),
    ("Books", "Printed and digital books")
]
cur.executemany("INSERT INTO Categories (name, description) VALUES (?, ?)", categories)

products = [
    ("Laptop", 120000.00, 10, 1),
    ("Smartphone", 50000.00, 20, 1),
    ("Men's T-Shirt", 1500.00, 50, 2),
    ("Blender", 3500.00, 15, 3),
    ("Basketball", 2500.00, 30, 4),
    ("Cooking Set", 8000.00, 12, 3),
    ("Novel Book", 1200.00, 40, 5),
    ("Headphones", 4000.00, 25, 1),
    ("Women’s Jeans", 3200.00, 18, 2),
    ("Yoga Mat", 1800.00, 22, 4)
]
cur.executemany("INSERT INTO Products (name, price, stock, category_id) VALUES (?, ?, ?, ?)", products)

orders = [
    (1, "2026-02-01", 124000.00),
    (2, "2026-02-02", 50000.00),
    (3, "2026-02-03", 2700.00),
    (1, "2026-02-04", 6700.00),
    (4, "2026-02-05", 4300.00)
]
cur.executemany("INSERT INTO Orders (customer_id, order_date, total_amount) VALUES (?, ?, ?)", orders)

order_items = [
    (1, 1, 1, 120000.00),
    (1, 8, 1, 4000.00),
    (2, 2, 1, 50000.00),
    (3, 3, 1, 1500.00),
    (3, 7, 1, 1200.00),
    (4, 6, 1, 3500.00),
    (4, 9, 1, 3200.00),
    (5,10, 1, 1800.00),
    (2, 4, 1, 3500.00),
    (5, 5, 1, 2500.00)
]
cur.executemany("INSERT INTO OrderItems (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)", order_items)

conn.commit()
conn.close()

print("Database created and populated successfully!")
