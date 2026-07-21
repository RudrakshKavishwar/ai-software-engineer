import pytest
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from app.models.garbage_model import Garbage
from app.db.database import SessionLocal

@pytest.fixture(scope="module")
def db_session():
    session = SessionLocal()
    yield session
    session.close()

def test_garbage_model(db_session):
    # Test create
    garbage = Garbage(
        name="Test Garbage",
        type="plastic",
        weight=1.5,
        collection_date=datetime.utcnow()
    )
    db_session.add(garbage)
    db_session.commit()
    assert garbage.id is not None

    # Test read
    retrieved = db_session.query(Garbage).filter(Garbage.id == garbage.id).first()
    assert retrieved.name == "Test Garbage"
    assert retrieved.type == "plastic"
    assert retrieved.weight == 1.5

    # Test update
    retrieved.weight = 2.0
    db_session.commit()
    updated = db_session.query(Garbage).filter(Garbage.id == garbage.id).first()
    assert updated.weight == 2.0

    # Test delete
    db_session.delete(updated)
    db_session.commit()
    deleted = db_session.query(Garbage).filter(Garbage.id == garbage.id).first()
    assert deleted is None

def test_garbage_required_fields(db_session):
    with pytest.raises(IntegrityError):
        garbage = Garbage()
        db_session.add(garbage)
        db_session.commit()

def test_garbage_type_validation(db_session):
    with pytest.raises(ValueError):
        garbage = Garbage(
            name="Invalid Garbage",
            type="invalid_type",
            weight=1.0,
            collection_date=datetime.utcnow()
        )