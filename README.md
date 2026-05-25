# ChatbotBuilder-WL MVP

White-label embeddable AI chatbot builder.
Multi-tenant RAG platform. Ingest PDFs/URLs/text per client. Embeddable JS widget. Admin Streamlit UI.

## Features
- Isolated ChromaDB collections per client
- Basic text chunking and embedding
- Vanilla JS widget generation
- FastAPI backend, Streamlit admin

## Setup
1. Copy `.env.example` to `.env`. MOCK_LLM is enabled by default for tests.
2. Install requirements: `pip install -r requirements.txt`
3. Run tests: `pytest`
4. Run app: `uvicorn src.api:app --reload` and `streamlit run app.py` in separate terminals.
