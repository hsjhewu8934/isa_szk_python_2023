from sqlalchemy import Column, Integer, String, Float, create_engine, ForeignKey
from sqlalchemy.orm import declarative_base, Session, relationship


Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    # 1:n – lista zamówień
    orders = relationship("Order", back_populates="user")


class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True)
    product = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    # n:1 do User
    user = relationship("User", back_populates="orders")


engine = create_engine("sqlite:///relation_1_n.db")

Base.metadata.create_all(engine)


with Session(engine) as session:
    user = User(name="Anna")
    o1 = Order(product="Ksiazka", user=user)

    # session.add(user)
    # session.commit()

    anna = session.query(User).first()
    print([o.product for o in anna.orders])

