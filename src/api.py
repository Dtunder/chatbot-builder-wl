from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import Response
from pydantic import BaseModel
import os
from .client_manager import create_client, get_client
from .ingestion_engine import ingest
from .rag_engine import query
from .widget_generator import generate_widget_js

app = FastAPI(title="ChatbotBuilder-WL API")

class ClientCreateRequest(BaseModel):
    name: str
    config: dict = None

class IngestRequest(BaseModel):
    source: str
    source_type: str

class ChatRequest(BaseModel):
    question: str

@app.post("/clients")
def api_create_client(request: ClientCreateRequest):
    client_id = create_client(request.name, request.config)
    return {"client_id": client_id}

@app.post("/clients/{client_id}/ingest")
def api_ingest(client_id: str, request: IngestRequest):
    client = get_client(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    result = ingest(request.source, request.source_type, client_id)
    if result.get("status") == "error":
        raise HTTPException(status_code=400, detail=result.get("message"))

    return result

@app.post("/clients/{client_id}/chat")
def api_chat(client_id: str, request: ChatRequest):
    client = get_client(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    result = query(request.question, client_id)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])

    return result

@app.get("/clients/{client_id}/widget.js")
def api_get_widget(client_id: str, request: Request):
    client = get_client(client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")

    # Get base url for API calls from widget
    backend_url = str(request.base_url).rstrip('/')

    js_content = generate_widget_js(client_id, backend_url)
    return Response(content=js_content, media_type="application/javascript")
