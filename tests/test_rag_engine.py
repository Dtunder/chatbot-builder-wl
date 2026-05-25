import os
import pytest
from src.ingestion_engine import ingest
from src.rag_engine import query

@pytest.fixture(autouse=True)
def setup_env():
    os.environ["MOCK_LLM"] = "true"
    yield
    if "MOCK_LLM" in os.environ:
        del os.environ["MOCK_LLM"]

def test_query_no_data():
    client_id = "test_rag_client_empty"
    result = query("What is AI?", client_id)
    assert "I don't have any information" in result["answer"]

def test_query_with_data():
    client_id = "test_rag_client_1"

    # Ingest 3 texts
    ingest("Artificial intelligence is intelligence demonstrated by machines.", "text", client_id)
    ingest("Machine learning is a field of inquiry devoted to understanding and building methods that 'learn'.", "text", client_id)
    ingest("Deep learning is part of a broader family of machine learning methods.", "text", client_id)

    result = query("What is machine learning?", client_id)

    assert "Mock answer based on" in result["answer"]
    assert len(result["sources"]) > 0
