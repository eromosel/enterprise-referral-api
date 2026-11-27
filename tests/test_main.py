from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "message": "System operational -Engineer B",
    }


def test_get_referrals():
    response = client.get("/referrals")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "name": "John Smith",
            "status": "pending",
        },
        {
            "id": 2,
            "name": "Mary Johnson",
            "status": "approved",
        },
    ]
