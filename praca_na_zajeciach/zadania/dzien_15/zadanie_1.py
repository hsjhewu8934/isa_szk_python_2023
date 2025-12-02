import sqlite3


conn = sqlite3.connect("shop2.db")

cursor = conn.cursor()

cursor.execute("""
DROP TABLE products
"""
)



cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
               id INTEGER PRIMARY KEY,
               name TEXT,
               price REAL
               )
"""
               )


cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Jablko", 1.99))
cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Chleb", 1.99))
cursor.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Maslo", 1.99))

conn.commit()

print("Produkty po dodaniu:")

print()
cursor.execute("SELECT id, name, price FROM products")
for row in cursor.fetchall():
    print(row)


cursor.execute("UPDATE products SET price = ? WHERE name = ?", (4.99, "Chleb"))
conn.commit()

print()
cursor.execute("SELECT id, name, price FROM products")
for row in cursor.fetchall():
    print(row)

cursor.execute("DELETE FROM products WHERE name = ?", ("Jablko",))

print()
cursor.execute("SELECT id, name, price FROM products")
for row in cursor.fetchall():
    print(row)

conn.close()



