from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Table,
    create_engine,
    Sequence,
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

order_products = Table(
    "order_products",
    Base.metadata,
    Column("order_id", ForeignKey("orders.id"), primary_key=True),
    Column("product_id", ForeignKey("products.id"), primary_key=True),
)


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, Sequence("customer_id_seq"), primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)

    orders = relationship("Order", back_populates="customer")

    def __repr__(self):
        return f"<Customer id={self.id} name={self.name!r}>"


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, Sequence("product_id_seq"), primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)

    orders = relationship(
        "Order",
        secondary=order_products,
        back_populates="products",
    )

    def __repr__(self):
        return f"<Product id={self.id} name={self.name!r} price={self.price}>"


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, Sequence("order_id_seq"), primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)

    customer = relationship("Customer", back_populates="orders")
    products = relationship(
        "Product",
        secondary=order_products,
        back_populates="orders",
    )

    def __repr__(self):
        return f"<Order id={self.id} customer_id={self.customer_id}>"

engine = create_engine("oracle+oracledb://system:oracle123@localhost:1521/?service_name=FREEPDB1", echo=False)

