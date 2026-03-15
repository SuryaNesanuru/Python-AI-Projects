import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_invalid_file_extension():
    response = client.post(
        "/review",
        files={"file": ("test.txt", "some content")}
    )
    assert response.status_code == 400
    assert "Only .py and .js files are supported" in response.json()["detail"]
