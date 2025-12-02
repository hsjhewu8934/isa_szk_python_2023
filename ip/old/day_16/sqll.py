import sqlite3


con = sqlite3.connect("shob.db")

cursor = con.cursor()

cursor.execute ("CREATE TABLE if not exists  products(id integer primary key,name text,price real)")
cursor.execute("delete from  products")

cursor.execute("insert into products(name,price)values(?,?)",("Kawa",29.3))
cursor.execute("insert into products(id,name,price)values(?,?,?)",(15,"Glon",7.7))
cursor.execute("insert into products(name,price)values(?,?)",("Herbata",15.3))
#cursor.execute("insert into products(id,name,price)values(?,?,?)",(3,"Dzon",3.7))


cursor.execute("update products set price = ? where id =?" , (30.0,1))

cursor.execute("select id,name,price from products")
rows = cursor.fetchall()
print(rows)
print("before delete")

cursor.execute("delete from products where id = ?",(2,))


cursor.execute("select id,name,price from products")
rows = cursor.fetchall()
con.commit()
print(rows)
print("after delete")
