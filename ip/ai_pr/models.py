from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    Table,
    create_engine,
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

#Wymagania techniczne:
# OOP: podział na warstwy (logika, repozytorium, klient AI, UI)
# SQLAlchemy ORM + Alembic:
#baza SQLite
#modele: SessionModel ↔ MessageModel (relacja 1-N)
#minimum jedna migracja inicjalna
#Pliki:
# konfiguracja dostępu do Azure OpenAI z pliku .json
# katalog exports/ na wyeksportowane rozmowy


class ChatSession(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    messages = relationship("ChatMessage", back_populates="sessions")

    def to_csv_dict(self):
        return {
            "id": self.id,
            "name": self.title
        }

    def __repr__(self):
        return f"<Session id={self.id} name={self.name!r}>"

class ChatMessage(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("sessions.id"), nullable=False)
    Session = relationship("ChatSession", back_populates="messages")
    role = Column(String, nullable=False)
    content = Column(String, nullable=False)


    def to_csv_dict(self):
        return {
            "id": self.id,
            "session_id": self.session_id,
            "role": self.role,
            "content": self.content
        }

    def __repr__(self):
        return f"<Message id={self.id} customer_id={self.customer_id}>"

engine = create_engine("sqlite:///ai_chat_sessions.db", echo=False)
