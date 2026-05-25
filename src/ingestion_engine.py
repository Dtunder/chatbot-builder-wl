import os
import uuid
from typing import List
import chromadb
from sentence_transformers import SentenceTransformer
import requests
from bs4 import BeautifulSoup
import PyPDF2
from io import BytesIO

# Initialize embedding model
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

_chroma_client = None

def get_chroma_client():
    global _chroma_client
    if _chroma_client is None:
        CHROMA_PATH = os.getenv("CHROMA_PATH")
        if CHROMA_PATH:
            _chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        else:
            _chroma_client = chromadb.Client() # In-memory
    return _chroma_client

def get_collection(client_id: str):
    return get_chroma_client().get_or_create_collection(f"client_{client_id}")

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + chunk_size
        chunks.append(text[start:end])
        if end >= text_len:
            break
        start += chunk_size - overlap

    return chunks

def extract_text(source: str, source_type: str) -> str:
    if source_type == "text":
        return source
    elif source_type == "url":
        response = requests.get(source)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        return soup.get_text(separator=' ', strip=True)
    elif source_type == "pdf":
        if os.path.exists(source):
            text = ""
            with open(source, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            return text
        else:
            raise ValueError("PDF source path does not exist")
    else:
        raise ValueError(f"Unknown source_type: {source_type}")

def ingest(source: str, source_type: str, client_id: str) -> dict:
    try:
        text = extract_text(source, source_type)
        chunks = chunk_text(text)

        if not chunks:
            return {"status": "error", "message": "No text extracted"}

        embeddings = model.encode(chunks).tolist()
        ids = [str(uuid.uuid4()) for _ in chunks]

        collection = get_collection(client_id)
        collection.add(
            embeddings=embeddings,
            documents=chunks,
            ids=ids,
            metadatas=[{"source": source, "source_type": source_type}] * len(chunks)
        )

        return {
            "status": "success",
            "chunks_processed": len(chunks),
            "client_id": client_id
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
