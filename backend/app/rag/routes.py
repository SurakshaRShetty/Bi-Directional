from typing import Optional
import numpy as np
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.database import SessionLocal
from app.models.document import Document
from app.models.document_chunk import DocumentChunk
from app.core.dependencies import get_current_user_id
from app.core.local_embeddings import get_embedding
from app.llm.groq_client import generate_answer

router = APIRouter(prefix="/rag", tags=["RAG"])


# -----------------------------
# REQUEST SCHEMA
# -----------------------------
class RagRequest(BaseModel):
    query: str
    conversation_id: Optional[int] = None
    top_k: int = 5


# -----------------------------
# SAFE COSINE SIMILARITY
# -----------------------------
def cosine_similarity(a, b):
    a = np.array(a).reshape(-1)
    b = np.array(b).reshape(-1)

    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0

    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


# -----------------------------
# MAIN RAG ENDPOINT
# -----------------------------
@router.post("/answer")
def rag_answer(
    payload: RagRequest,
    user_id: int = Depends(get_current_user_id)
):
    db = SessionLocal()

    try:
        query = payload.query
        top_k = payload.top_k

        # 1️⃣ Embed query
        query_embedding = np.array(get_embedding(query)).reshape(-1)

        # 2️⃣ Get only user's chunks
        chunks = (
            db.query(DocumentChunk)
            .join(Document, Document.id == DocumentChunk.document_id)
            .filter(Document.user_id == user_id)
            .all()
        )

        if not chunks:
            return {
                "answer": "No documents uploaded.",
                "chunks_used": 0
            }

        scored_chunks = []

        # 3️⃣ Score each chunk
        for chunk in chunks:
            if not chunk.embedding:
                continue

            chunk_embedding = np.array(chunk.embedding).reshape(-1)

            if len(chunk_embedding) != len(query_embedding):
                continue

            score = cosine_similarity(query_embedding, chunk_embedding)

            scored_chunks.append({
                "score": score,
                "text": chunk.text
            })

        if not scored_chunks:
            return {
                "answer": "No valid embeddings found.",
                "chunks_used": 0
            }

        # 4️⃣ Sort by similarity
        scored_chunks.sort(key=lambda x: x["score"], reverse=True)

        # DEBUG (optional)
        print("Top 3 scores:", [s["score"] for s in scored_chunks[:3]])

        # 5️⃣ Select top K
        top_chunks = [item["text"] for item in scored_chunks[:top_k]]

        context = "\n\n".join(top_chunks)

        # 6️⃣ Generate final answer
        answer = generate_answer(query, context)

        return {
            "answer": answer,
            "chunks_used": len(top_chunks)
        }

    finally:
        db.close()