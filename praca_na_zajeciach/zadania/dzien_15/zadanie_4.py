from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import declarative_base, Session


Base = declarative_base()

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float)


engine = create_engine("sqlite:///products.db")

Base.metadata.create_all(engine)

# with Session(engine) as session:
#     product = Product(name="Jablko", price=1.23)
#     product2 = Product(name="Banan", price=1)

#     session.add_all([product, product2])
#     session.commit()


# with Session(engine) as session:
#     products = session.query(Product).all()
#     for p in products:
#         print(f"{p.id} {p.name} - {p.price}")


# with Session(engine) as session:
#     product = Product(name="Mango", price=12.99)
#     product2 = Product(name="Ananas", price=1)
#     product3 = Product(name="Kiwi", price=13)

#     session.add_all([product, product2, product3])
#     session.commit()    


with Session(engine) as session:
    expensive_products = (
        session.query(Product)
        .filter(Product.price > 10)
        .order_by(Product.price.desc())
        .all()
    )

    for p in expensive_products:
        print(f"{p.name} - {p.price} zl")


    all_products = session.query(Product).all()
    print(all_products)

avg_price_py = sum(p.price for p in all_products) / len(all_products)

print(avg_price_py)
