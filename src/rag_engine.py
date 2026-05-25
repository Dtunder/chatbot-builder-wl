import os
import google.generativeai as genai
from .ingestion_engine import get_collection, model

def query(question: str, client_id: str) -> dict:
    try:
        collection = get_collection(client_id)

        # Check if collection has elements
        if collection.count() == 0:
            return {"answer": "I don't have any information to answer that question.", "sources": []}

        question_embedding = model.encode([question]).tolist()

        results = collection.query(
            query_embeddings=question_embedding,
            n_results=5
        )

        documents = results["documents"][0] if results["documents"] else []
        sources = results["metadatas"][0] if results["metadatas"] else []

        context = "\n\n".join(documents)

        is_mock = os.getenv("MOCK_LLM", "false").lower() == "true"

        if is_mock:
            answer = f"Mock answer based on {len(documents)} sources found."
        else:
            api_key = os.getenv("GOOGLE_API_KEY")
            if not api_key:
                return {"error": "GOOGLE_API_KEY not configured"}

            genai.configure(api_key=api_key)
            generative_model = genai.GenerativeModel('gemini-pro')

            prompt = f"Context information is below.\n---------------------\n{context}\n---------------------\nGiven the context information and not prior knowledge, answer the query.\nQuery: {question}\nAnswer: "
            response = generative_model.generate_content(prompt)
            answer = response.text

        return {
            "answer": answer,
            "sources": sources
        }
    except Exception as e:
        return {"error": str(e)}
