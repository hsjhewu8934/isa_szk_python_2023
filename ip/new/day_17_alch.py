
from sqlalchemy import Column,Integer,String,Float,create_engine
from sqlalchemy.orm import declarative_base,Session

Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    id    = Column(Integer,primary_key=True)
    name  = Column(String, nullable=False)
    price = Column(Float)

engine = create_engine("sqlite:///products.db")    
Base.metadata.create_all(engine)

with Session(engine) as session:
    p1 = Product(name="Jablko",price=1.23)
    p2 = Product(name="Banan",price=1)

#    session.add_all([p1,p2])
    session.commit()
    
with Session(engine) as s1:
    products = s1.query(Product).all()
    for p in products:
        print(f"{p.id} {p.name} - {p.price}")

with Session(engine) as s2:
    p1 = Product(name="Mango",price=12.99)
    p2 = Product(name="Ananas",price=1)
    p3 = Product(name="Kiwi",price=13)

#    s2.add_all([p1,p2,p3])
    s2.commit()

with Session(engine) as s3:
    expensive_product = (
            s3.query(Product)
            .filter(Product.price > 10)
            .order_by(Product.price.desc())
            .all()
    )
    for p in expensive_product:
        print(f"{p.name} {p.price} zl")
    all_products = s3.query(Product).all()
    avg_price = sum(p.price for p in all_products)/len(all_products)
    print(avg_price)
