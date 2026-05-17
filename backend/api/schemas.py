"""
Pydantic schemas for API request/response validation
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

class PaperResponse(BaseModel):
    """Response model for a single paper"""
    id: int
    arxiv_id: str
    title: str
    authors: List[str]
    abstract: Optional[str]=None
    published_date: date
    url: str
    category: str

    class Config:
        from_attributes = True

class SearchResult(BaseModel):
    """Single search result with similarity score"""
    paper: PaperResponse
    distance : float = Field(..., description="Similarity score 0-1 (higher is better)")
    similarity_score : float = Field(..., description="Similarity score 0-1 (higher is better)")

class SearchResponse(BaseModel):
    """Response model for search endpoint"""
    query:str
    total_results:int
    results:List[SearchResult]
    processing_time:float

class SearchRequest(BaseModel):
    """Request model for search endpoint"""
    query: str = Field(..., min_length=3, max_length=500, description="Search query")
    top_k: int = Field(default=10,ge=1, le=100, description="Number of results to return")
    category: Optional[str] = Field(default=None, description="Filter by category (e.g., cs.AI, cs.LG)")
    date_from: Optional[date] = Field(None, description="Filter papers published after this date")
    date_to: Optional[date] = Field(None, description="Filter papers published before this date")

class PaperListResponse(BaseModel):
    """Response model for listing papers"""
    total: int
    page: int
    page_size: int
    papers: List[PaperResponse]

class StatsResponse(BaseModel):
    """Response model for database statistics"""
    total_papers: int
    total_embeddings: int
    categories: dict
    date_range: dict


class SummaryResponse(BaseModel):
    """Response model for AI-generated paper summary"""
    paper_id: int
    summary: Optional[str] = None
    problem_statement: Optional[str] = None
    research_gaps: Optional[str] = None
    future_work: Optional[str] = None
    model_name: Optional[str] = None
    generated_at: Optional[str] = None

    class Config:
        from_attributes = True


