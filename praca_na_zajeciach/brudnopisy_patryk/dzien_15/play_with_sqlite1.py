import sqlite3


conn = sqlite3.connect("shop.db")

cursor = conn.cursor()


# cursor.execute("""
# CREATE TABLE products (
#     id INTEGER PRIMARY KEY,
#     name TEXT,
#     price REAL
# )
# """
# )


# cursor.execute(
#     "INSERT INTO products (name, price) VALUES (?, ?)",
#     ("Kawa", 29.0)
# )


# cursor.execute(
#     "UPDATE products SET price = ? WHERE id = ?", (30.0, 1)
# )


# cursor.execute(
#     "DELETE FROM products WHERE id = ?", (1,)
# )


# conn.commit()

# cursor.execute("SELECT id, name, price FROM products")

# rows = cursor.fetchall()

# print(rows)


# cursor.execute("""
# CREATE TABLE customers (
#     id INTEGER PRIMARY KEY,
#     name TEXT NOT NULL
# )
# """)

# cursor.execute("""
# CREATE TABLE orders (
#     id INTEGER PRIMARY KEY,
#     customer_id INTEGER NOT NULL,
#     total REAL,
#     FOREIGN KEY(customer_id) REFERENCES customers(id)
# )
# """)


# for name in ("Jan", "Malwina"):
#     cursor.execute(
#         "INSERT INTO customers (name) VALUES (?)",
#         (name,)
#     )

# for customer_id in (1, 2):
#     for i in range(3):
#         cursor.execute(
#             "INSERT INTO orders (customer_id, total) VALUES (?, ?)",
#             (customer_id, 10  * i * customer_id)
#         )

# conn.commit()

cursor.execute("""
SELECT customers.name, orders.total
FROM customers
LEFT JOIN orders ON customers.id = orders.customer_id
""")

rows = cursor.fetchall()
print(rows)
