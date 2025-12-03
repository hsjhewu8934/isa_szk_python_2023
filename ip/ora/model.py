# model.py
from sqlalchemy import create_engine,ForeignKey, Column, Integer, String,Float
from sqlalchemy.orm import declarative_base,Session,relationship,Mapped, mapped_column,DeclarativeBase,sessionmaker

Base = declarative_base()


# Base class for all database models
Base = declarative_base()

# Define a simple User model
class Customer(Base):
    __tablename__ = 'customers'
    id          = Column(Integer, primary_key=True, autoincrement=True)
    name        = Column(String(50), nullable=False)
    orders      = relationship("Order", back_populates="customers")

class Product(Base):
    __tablename__ = 'products'
    id          = Column(Integer, primary_key=True, autoincrement=True)
    name        = Column(String(50), nullable=False)
    price       = Column(Float,nullable=False)
    orders = relationship("Order", back_populates="products")

class Order(Base):
    __tablename__ = 'orders'
    id          = Column(Integer, primary_key=True, autoincrement=True)
    name        = Column(String(50), nullable=False)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    product_id  = Column(Integer, ForeignKey("products.id"))

    customers   = relationship("Customer", back_populates="orders")
    products    = relationship("Product" , back_populates="orders")



# Database connection
DATABASE_URL = "sqlite:///./example.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)




