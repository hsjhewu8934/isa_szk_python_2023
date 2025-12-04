import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import Base


@pytest.fixture
def db_session(mocker):
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()

    mocker.patch("src.app.engine_factory", return_value=engine)

    try:
        yield db
    finally:
        db.rollback()
        db.close()
