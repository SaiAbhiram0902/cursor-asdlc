import sqlite3
import json
import os

# Paths
DATA_JSON_PATH = "data/ecom_data.json"
DB_PATH = "db/ecom.db"

# Load JSON data
with open(DATA_JSON_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

# Ensure 'db' directory exists
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)
conn.execute('PRAGMA foreign_keys = ON;')
cur = conn.cursor()

# Create tables if they do not exist
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    created_at TEXT NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    order_id INTEGER,
    amount REAL NOT NULL,
    method TEXT NOT NULL,
    payment_date TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id)
)
""")

# Insert data
def insert_many(table, rows, columns):
    placeholders = ','.join('?' * len(columns))
    colnames = ','.join(columns)
    sql = f"INSERT INTO {table} ({colnames}) VALUES ({placeholders})"
    values = ([row[col] for col in columns] for row in rows)
    cur.executemany(sql, values)

insert_many('users', data['users'], ['id', 'name', 'email', 'created_at'])
insert_many('products', data['products'], ['id', 'name', 'category', 'price'])
insert_many('orders', data['orders'], ['id', 'user_id', 'order_date', 'status'])
insert_many('order_items', data['order_items'], ['id', 'order_id', 'product_id', 'quantity', 'price'])
insert_many('payments', data['payments'], ['id', 'order_id', 'amount', 'method', 'payment_date', 'status'])

conn.commit()
conn.close()
