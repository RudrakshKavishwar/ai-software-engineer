import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.session import Base, get_db
from app.models.translation import Translation
from app.schemas.translation import TranslationCreate

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_translate_text():
    test_data = {
        "source_text": "hello",
        "source_lang": "en",
        "target_lang": "hi"
    }
    response = client.post("/api/translate/", json=test_data)
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    assert isinstance(data["translated_text"], str)
    assert len(data["translated_text"]) > 0

def test_translation_history():
    response = client.get("/api/translations/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_translation_with_invalid_language():
    test_data = {
        "source_text": "hello",
        "source_lang": "invalid",
        "target_lang": "hi"
    }
    response = client.post("/api/translate/", json=test_data)
    assert response.status_code == 400

def test_translation_with_empty_text():
    test_data = {
        "source_text": "",
        "source_lang": "en",
        "target_lang": "hi"
    }
    response = client.post("/api/translate/", json=test_data)
    assert response.status_code == 422

def test_translation_with_same_languages():
    test_data = {
        "source_text": "hello",
        "source_lang": "en",
        "target_lang": "en"
    }
    response = client.post("/api/translate/", json=test_data)
    assert response.status_code == 400