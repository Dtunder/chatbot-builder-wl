from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_create_client_api():
    response = client.post("/clients", json={"name": "API Corp"})
    assert response.status_code == 200
    assert "client_id" in response.json()

def test_ingest_and_chat_api():
    # 1. Create client
    response = client.post("/clients", json={"name": "API Flow Corp"})
    client_id = response.json()["client_id"]

    # 2. Ingest
    response = client.post(f"/clients/{client_id}/ingest", json={
        "source": "API test text.",
        "source_type": "text"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "success"

    # 3. Chat
    response = client.post(f"/clients/{client_id}/chat", json={
        "question": "What is the test?"
    })
    assert response.status_code == 200
    assert "answer" in response.json()
    assert "sources" in response.json()

def test_get_widget_api():
    response = client.post("/clients", json={"name": "Widget Corp"})
    client_id = response.json()["client_id"]

    response = client.get(f"/clients/{client_id}/widget.js")
    assert response.status_code == 200
    assert "application/javascript" in response.headers["content-type"]
    assert client_id in response.text
