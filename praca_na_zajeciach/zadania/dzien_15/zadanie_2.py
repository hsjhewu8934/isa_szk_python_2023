import sqlite3

conn = sqlite3.connect("shop_orders.db")
cur = conn.cursor()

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
    created_at TEXT,
    FOREIGN KEY(customer_id) REFERENCES customers(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_name TEXT,
    quantity INTEGER,
    price REAL,
    FOREIGN KEY(order_id) REFERENCES orders(id)
);
""")


customers = [("Anna",), ("Bartek",), ("Celina",)]
cur.executemany("INSERT INTO customers (name) VALUES (?)", customers)
conn.commit()
cur.execute("SELECT id, name FROM customers")
print("Klienci:")
for row in cur.fetchall():
    print(row)
print("-" * 40)

orders = [
    (1, "2025-11-27 10:00"),
    (1, "2025-11-27 12:00"),
    (2, "2025-11-27 09:30"),
    (3, "2025-11-27 11:15"),
    (3, "2025-11-27 15:00"),
]

cur.executemany(
    "INSERT INTO orders (customer_id, created_at) VALUES (?, ?)",
    orders,
)
conn.commit()



order_items = [
    (1, "Jabłko", 3, 1.50),
    (1, "Banany", 2, 4.00),

    (2, "Kawa", 1, 15.00),
    (2, "Ciastko", 4, 3.50),

    (3, "Mleko", 2, 3.20),
    (3, "Chleb", 1, 4.50),

    (4, "Makaron", 3, 5.00),
    (4, "Sos pomidorowy", 2, 4.20),

    (5, "Herbata", 1, 12.00),
    (5, "Czekolada", 2, 6.50),
]

cur.executemany(
    "INSERT INTO order_items (order_id, product_name, quantity, price) VALUES (?, ?, ?, ?)",
    order_items,
)
conn.commit()

cur.execute(
"""
SELECT o.id,
c.name,
o.created_at,
SUM(oi.quantity * oi.price)
FROM orders o
JOIN customers c ON c.id=o.customer_id
JOIN order_items oi ON oi.order_id=o.id
GROUP BY order_id
"""
)

for order_id, customer_name, created_at, total_value in cur.fetchall():
    print(
        f"Zamowienie {order_id} | klient: {customer_name}, data: {created_at} | suma: {total_value}"
    )
