from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db
import app.database as db_models

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_api.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_create_department():
    response = client.post("/departments/", json={"name": "Recursos Humanos"})
    assert response.status_code == 200
    assert response.json()["name"] == "Recursos Humanos"

def test_create_duplicate_department():
    response = client.post("/departments/", json={"name": "Recursos Humanos"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Department with this name already registered"

def test_get_departments():
    response = client.get("/departments/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_collaborator():
    client.post("/departments/", json={"name": "TI"})
    response = client.post("/collaborators/", json={"full_name": "João Silva", "department_id": 2})
    assert response.status_code == 200
    assert response.json()["full_name"] == "João Silva"

def test_get_collaborators():
    response = client.get("/collaborators/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_dependent_for_collaborator():
    response = client.post("/collaborators/1/dependents/", json={"name": "Maria Silva"})
    assert response.status_code == 200
    assert response.json()["name"] == "Maria Silva"

def test_create_dependent_for_nonexistent_collaborator():
    response = client.post("/collaborators/999/dependents/", json={"name": "Fulano"})
    assert response.status_code == 404
    assert response.json()["detail"] == "Collaborator not found"
