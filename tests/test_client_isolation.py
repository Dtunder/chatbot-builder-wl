from src.ingestion_engine import ingest
from src.rag_engine import query

def test_client_isolation():
    client_a = "client_a_isolated"
    client_b = "client_b_isolated"

    ingest("Client A's secret info is APPLE", "text", client_a)
    ingest("Client B's secret info is BANANA", "text", client_b)

    # Query A
    result_a = query("What is the secret?", client_a)
    # Since we use MOCK_LLM, answer is generic, but let's check sources
    assert len(result_a["sources"]) > 0
    # The actual document is not returned in the API output directly but we can access it if we query the collection directly or modify the query output.
    # Let's check the sources metadata
    assert result_a["sources"][0]["source"] == "Client A's secret info is APPLE"

    # Query B
    result_b = query("What is the secret?", client_b)
    assert len(result_b["sources"]) > 0
    assert result_b["sources"][0]["source"] == "Client B's secret info is BANANA"
