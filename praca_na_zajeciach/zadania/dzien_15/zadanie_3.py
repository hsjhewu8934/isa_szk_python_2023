import sqlite3

conn = sqlite3.connect("shop_orders2.db")
cur = conn.cursor()

print("\nLista zamowien")

cur.executescript("""
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    FOREIGN KEY(order_id) REFERENCES orders(id)
);
""")

# --- Przykładowe dane ---
cur.executemany("INSERT INTO customers (name) VALUES (?)", [
    ("Anna",),
    ("Bartek",),
    ("Celina",),
])

cur.executemany("INSERT INTO orders (customer_id, created_at) VALUES (?, ?)", [
    (1, "2025-11-27 10:00"),
    (1, "2025-11-27 14:00"),
    (2, "2025-11-27 12:00"),
])

cur.executemany("INSERT INTO order_items (order_id, product_name, quantity, price) VALUES (?, ?, ?, ?)", [
    (1, "Jabłko", 2, 1.50),
    (1, "Banany", 3, 2.00),

    (2, "Kawa", 1, 15.00),

    (3, "Chleb", 1, 4.50),
    (3, "Masło", 1, 6.00),
])

conn.commit()

cur.execute(
"""SELECT o.id,

c.name,
o.created_at,
SUM(oi.quantity * oi.price)
FROM orders o
JOIN customers c ON c.id=o.customer_id
JOIN order_items oi ON oi.order_id=o.id
GROUP BY o.id, c.name, o.created_at
"""
)
for row in cur.fetchall():
    print(row)


print("\nSuma zamówień klienta:")
cur.execute("""SELECT
    c.name,
    SUM(oi.quantity * oi.price)
FROM customers c
JOIN orders o ON o.customer_id = c.id
JOIN order_items oi ON oi.order_id = o.id
GROUP BY c.id
ORDER BY SUM(oi.quantity * oi.price) DESC;
""")
print(cur.fetchall())

print("\nKlient z największą liczbą zamówień:")
cur.execute("""SELECT
    c.name,
    COUNT(o.id) AS order_count
FROM customers c
JOIN orders o ON o.customer_id = c.id
GROUP BY c.id
ORDER BY order_count DESC
LIMIT 1;
""")
print(cur.fetchone())
