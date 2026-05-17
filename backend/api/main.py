"""
FastAPI application for AI Research Paper Analyzer
Week 8: Advanced Search Features - filters, sorting, autocomplete
"""
import os
import faiss
import numpy as np
import requests as http_requests
from datetime import datetime
from typing import Optional, List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from database.db_connection import get_db_session
from models import Paper, Summary
from cache import get_cache, set_cache, is_cache_running
from dotenv import load_dotenv

load_dotenv()


# ── Pydantic schemas for chat endpoint ──────────────────────────
class ChatHistoryItem(BaseModel):
    role: str   # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    history: List[ChatHistoryItem] = []

app = FastAPI(
    title="AI Research Paper Analyzer API",
    description="Semantic search and analysis of AI research papers from arXiv",
    version="0.3.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and FAISS index once at startup
print("📦 Loading embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

print("📊 Loading FAISS index...")
faiss_index = faiss.read_index("faiss_index.index")
paper_ids = np.load("paper_ids.npy")
print(f"✅ Ready! Index has {faiss_index.ntotal} vectors")


@app.get("/")
async def root():
    return {
        "message": "AI Research Paper Analyzer API",
        "version": "0.3.0",
        "status": "running",
        "cache": "connected" if is_cache_running() else "disconnected",
        "total_papers": faiss_index.ntotal
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "redis": is_cache_running(),
        "faiss_vectors": faiss_index.ntotal
    }


@app.get("/search")
async def semantic_search(
    query: str,
    top_k: int = 10,
    category: Optional[str] = None,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    sort_by: str = "relevance"  # relevance | date
):
    """
    Semantic search with optional filters:
    - category: e.g., cs.AI, cs.LG, cs.CL, stat.ML, cs.NE, cs.CV
    - year_from / year_to: filter by publication year
    - sort_by: 'relevance' or 'date'
    """
    # Build cache key including all filter params
    cache_key = f"search:{query}:{top_k}:{category}:{year_from}:{year_to}:{sort_by}"
    cached = get_cache(cache_key)
    if cached:
        cached["from_cache"] = True
        return cached

    # Generate query embedding
    query_embedding = model.encode([query]).astype('float32')

    # Search FAISS - get more results to allow for filtering
    fetch_k = min(top_k * 10, faiss_index.ntotal)
    distances, indices = faiss_index.search(query_embedding, fetch_k)

    # Fetch and filter paper details from DB
    session = get_db_session()
    results = []

    for i, idx in enumerate(indices[0]):
        if idx == -1:
            continue
        if len(results) >= top_k:
            break

        db_paper_id = int(paper_ids[idx])
        paper = session.query(Paper).filter(Paper.id == db_paper_id).first()
        if not paper:
            continue

        # Apply category filter
        if category and paper.category != category:
            continue

        # Apply year filters
        if year_from and paper.published_date.year < year_from:
            continue
        if year_to and paper.published_date.year > year_to:
            continue

        results.append({
            "id": paper.id,
            "arxiv_id": paper.arxiv_id,
            "title": paper.title,
            "authors": paper.authors,
            "abstract": paper.abstract[:300] + "...",
            "url": paper.url,
            "category": paper.category,
            "published_date": str(paper.published_date),
            "distance": float(distances[0][i])
        })

    session.close()

    # Apply sorting
    if sort_by == "date":
        results.sort(key=lambda x: x["published_date"], reverse=True)

    response = {
        "query": query,
        "count": len(results),
        "filters": {
            "category": category,
            "year_from": year_from,
            "year_to": year_to,
            "sort_by": sort_by
        },
        "papers": results,
        "from_cache": False
    }

    set_cache(cache_key, response)
    return response


@app.get("/autocomplete")
async def autocomplete(query: str, limit: int = 5):
    """
    Return top paper titles matching the query prefix for autocomplete suggestions
    """
    cache_key = f"autocomplete:{query}:{limit}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    session = get_db_session()
    papers = session.query(Paper.title, Paper.category)\
        .filter(Paper.title.ilike(f"%{query}%"))\
        .limit(limit).all()
    session.close()

    suggestions = [{"title": p.title, "category": p.category} for p in papers]
    result = {"query": query, "suggestions": suggestions}

    set_cache(cache_key, result, ttl=3600)  # Cache for 1 hour
    return result


@app.get("/categories")
async def get_categories():
    """Get all available categories with paper counts"""
    cache_key = "categories_list"
    cached = get_cache(cache_key)
    if cached:
        return cached

    session = get_db_session()
    from sqlalchemy import func
    category_counts = session.query(
        Paper.category,
        func.count(Paper.id).label("count")
    ).group_by(Paper.category).all()
    session.close()

    result = {
        "categories": [
            {"category": c.category, "count": c.count}
            for c in category_counts
        ]
    }

    set_cache(cache_key, result, ttl=3600)
    return result


@app.get("/papers/{paper_id}")
async def get_paper(paper_id: int):
    """Get paper details by ID"""
    cache_key = f"paper:{paper_id}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    session = get_db_session()
    paper = session.query(Paper).filter(Paper.id == paper_id).first()
    session.close()

    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    result = {
        "id": paper.id,
        "arxiv_id": paper.arxiv_id,
        "title": paper.title,
        "authors": paper.authors,
        "abstract": paper.abstract,
        "url": paper.url,
        "category": paper.category,
        "published_date": str(paper.published_date)
    }

    set_cache(cache_key, result)
    return result


@app.get("/papers/{paper_id}/summary")
async def get_paper_summary(paper_id: int):
    """Get AI-generated summary for a paper"""
    cache_key = f"summary:{paper_id}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    session = get_db_session()
    summary = session.query(Summary).filter(Summary.paper_id == paper_id).first()
    session.close()

    if not summary:
        raise HTTPException(status_code=404, detail="Summary not found. Run summarizer first.")

    result = {
        "paper_id": paper_id,
        "summary": summary.summary,
        "problem_statement": summary.problem_statement,
        "research_gaps": summary.research_gaps,
        "future_work": summary.future_work,
        "generated_at": str(summary.generated_at)
    }

    set_cache(cache_key, result)
    return result


@app.get("/stats")
async def get_stats():
    """Get overall database statistics"""
    cache_key = "db_stats"
    cached = get_cache(cache_key)
    if cached:
        return cached

    session = get_db_session()
    from sqlalchemy import func
    total_papers = session.query(func.count(Paper.id)).scalar()
    total_summaries = session.query(func.count(Summary.id)).scalar()
    oldest = session.query(func.min(Paper.published_date)).scalar()
    newest = session.query(func.max(Paper.published_date)).scalar()
    session.close()

    result = {
        "total_papers": total_papers,
        "total_summaries": total_summaries,
        "faiss_vectors": faiss_index.ntotal,
        "date_range": {
            "oldest": str(oldest),
            "newest": str(newest)
        }
    }

    set_cache(cache_key, result, ttl=3600)
    return result


@app.post("/papers/{paper_id}/chat")
async def chat_with_paper(paper_id: int, body: ChatRequest):
    """
    Chat with Groq AI about a specific paper.
    The AI is primed with the full paper context (abstract + AI analysis).
    """
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        raise HTTPException(
            status_code=503,
            detail="GROQ_API_KEY is not configured. Add it to backend/.env to enable chat."
        )

    # Fetch paper + summary from DB
    session = get_db_session()
    paper = session.query(Paper).filter(Paper.id == paper_id).first()
    summary = session.query(Summary).filter(Summary.paper_id == paper_id).first()
    session.close()

    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")

    # Build a rich system prompt with the paper's full context
    authors_str = ", ".join(paper.authors) if paper.authors else "Unknown"
    system_prompt = f"""You are an expert AI research assistant. You have been given complete information about the following academic research paper. Your job is to answer questions about this paper clearly, accurately, and helpfully. If the user asks about something not covered in the paper, be honest about it.

PAPER INFORMATION:
Title: {paper.title}
Authors: {authors_str}
Category: {paper.category}
Published: {paper.published_date}
arXiv URL: {paper.url}

ABSTRACT:
{paper.abstract}
"""

    if summary:
        system_prompt += f"""
AI-GENERATED ANALYSIS:
- Summary: {summary.summary}
- Problem Statement: {summary.problem_statement}
- Research Gaps / Limitations: {summary.research_gaps}
- Future Work Suggestions: {summary.future_work}
"""
    else:
        system_prompt += "\nNote: No AI analysis has been generated for this paper yet. Base your answers on the abstract above."

    # Assemble messages with history
    messages = [{"role": "system", "content": system_prompt}]
    for item in body.history:
        messages.append({"role": item.role, "content": item.content})
    messages.append({"role": "user", "content": body.message})

    # Call Groq API (OpenAI-compatible endpoint)
    try:
        response = http_requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {groq_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1024,
            },
            timeout=30,
        )
        response.raise_for_status()
    except http_requests.exceptions.Timeout:
        raise HTTPException(status_code=504, detail="Groq API timed out. Please try again.")
    except http_requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Groq API error: {str(e)}")

    data = response.json()
    reply = data["choices"][0]["message"]["content"]

    return {"reply": reply, "paper_id": paper_id}