from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, Session

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)


engine = create_engine("sqlite:///example.db")

Base.metadata.create_all(engine)



with Session(engine) as session:
    user = User(name="Jan", email="jan@example.com")
    session.add(user)
    session.commit()


with Session(engine) as session:
    users = session.query(User).all()
    for u in users:
        print(u.id, u.name)
