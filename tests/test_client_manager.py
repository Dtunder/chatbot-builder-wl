from src.client_manager import create_client, get_client, list_clients

def test_create_and_get_client():
    client_id = create_client("Test Corp", {"theme": "dark"})

    client = get_client(client_id)
    assert client is not None
    assert client["id"] == client_id
    assert client["name"] == "Test Corp"
    assert client["config"] == {"theme": "dark"}

def test_list_clients():
    create_client("List Corp 1")
    create_client("List Corp 2")

    clients = list_clients()
    assert len(clients) >= 2
    names = [c["name"] for c in clients]
    assert "List Corp 1" in names
    assert "List Corp 2" in names

def test_get_nonexistent_client():
    client = get_client("does-not-exist")
    assert client is None
