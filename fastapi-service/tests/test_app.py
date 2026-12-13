from fastapi.testclient import TestClient

from guild_fastapi.app import app


def test_liveness_and_readiness_endpoints() -> None:
    with TestClient(app) as client:
        assert client.get("/healthz").json() == {"status": "ok"}
        assert client.get("/readyz").json() == {"status": "ready"}


def test_greeting_validates_and_returns_a_response() -> None:
    with TestClient(app) as client:
        response = client.post("/v1/greeting", json={"name": " Guild "})

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Guild!"}


def test_greeting_rejects_invalid_input() -> None:
    with TestClient(app) as client:
        response = client.post("/v1/greeting", json={"name": " "})

    assert response.status_code == 422
