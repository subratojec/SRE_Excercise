import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
client = TestClient(app)

def test_healthcheck():
    response = client.get("/healthcheck")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_student():
    payload = {
        "name": "Test user",
        "rollno": "0202",
        "email": "testinguser@email.com",
        "age": 33,
        "cgpa": 7,
        "department": "CSE",
        "yoad": 2024
    }
    response = client.post("/api/v1/students",json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["rollno"] == payload["rollno"]
    assert data["email"] == payload["email"]


def test_get_students():
    response = client.get("/api/v1/students")
    assert response.status_code == 200
    assert isinstance(response.json(),list)

def test_get_student_by_id():
    response = client.get("/api/v1/students/1")
    assert response.status_code in (200,404)

def test_delete_student():
    response = client.delete("/api/v1/students/1")
    assert response.status_code in (200,404)