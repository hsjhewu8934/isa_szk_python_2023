import oracledb

conn = oracledb.connect(
    user="system",
    password="oracle123",
    dsn="localhost/FREEPDB1"
)

cur = conn.cursor()
cur.execute("SELECT 'dziala!' FROM dual")
print(cur.fetchone())

