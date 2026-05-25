from src.ingestion_engine import chunk_text, ingest

def test_chunk_text():
    # 500 chars limit, 50 overlap
    text = "A" * 1000
    chunks = chunk_text(text, chunk_size=500, overlap=50)

    assert len(chunks) == 3
    assert len(chunks[0]) == 500
    assert len(chunks[1]) == 500
    assert len(chunks[2]) == 100 # 1000 - 500 = 500 remaining. second chunk takes 50 overlap + 450 new. remaining is 50. Wait, 1000 chars. 1st: 0-500. 2nd: 450-950. 3rd: 900-1000 (100 chars).

def test_ingest_text():
    client_id = "test_ingest_client_1"
    result = ingest("This is a simple text.", "text", client_id)

    assert result["status"] == "success"
    assert result["chunks_processed"] == 1
    assert result["client_id"] == client_id
