# Research Paper Analyzer - 3 Month Implementation Roadmap

**Project**: AI-powered Research Paper Discovery & Semantic Search System  
**Duration**: 13 weeks (3 months)  
**Status**: MVP Phase (Minimum Viable Product)  
**Tech Stack**: Python, FastAPI, PostgreSQL, Mistral 7B (via Ollama), React, FAISS  
**Cost**: $0 (completely free)

---

## Table of Contents
1. [Executive Summary](#executive-summary)
2. [Research Context](#research-context)
3. [Project Architecture](#project-architecture)
4. [Month 1: Foundation (Weeks 1-4)](#month-1-foundation-weeks-1-4)
5. [Month 2: Intelligence Layer (Weeks 5-9)](#month-2-intelligence-layer-weeks-5-9)
6. [Month 3: UI & Deployment (Weeks 10-13)](#month-3-ui--deployment-weeks-10-13)
7. [How We Differ From Competitors](#how-we-differ-from-competitors)
8. [Git Repository Structure](#git-repository-structure)
9. [Deployment & Testing](#deployment--testing)
10. [Risk Mitigation](#risk-mitigation)

---

## Executive Summary

This project builds an **Intelligent Research Paper Analysis System** - a privacy-first, semantically-aware research discovery platform. Users search papers by **meaning** (semantic search) and get **deep insights** about each paper. The system:

- Scrapes 10,000+ papers from arXiv API (free)
- Generates AI summaries using **Mistral 7B locally** (~10 sec per paper, offline)
- Extracts **5 key insights** from each paper:
  1. Paper title & metadata
  2. What is this paper about? (summary)
  3. What problem does it solve?
  4. What are its limitations/research gaps?
  5. How can these gaps be solved? (future work suggestions)
- Creates intelligent embeddings for semantic search (FAISS)
- Provides a web interface for researchers to discover papers WITH actionable insights
- Fully self-hosted and deployable on cloud or personal PC

**Core advantage**: Local LLM + no API costs + privacy-first + research gap identification = alternative to proprietary systems like Semantic Scholar. **Researchers can identify future research opportunities by finding unfilled research gaps.**

---

## Research Context

### Related Academic Papers (2024-2026)

1. **"Academic Literature Recommendation in Large-scale Citation Networks Enhanced by Large Language Models"** 
   - Liu et al. (2025) | ACM Digital Library
   - Addresses: Using LLMs for scholarly recommendation
   - *Relevance*: Your project implements this on local LLMs

2. **"Learn Before Represent: Bridging Generative and Contrastive Learning for Domain-Specific LLM Embeddings"**
   - Liang et al. (2026) | arXiv:2601.11124
   - Addresses: Domain-specific embeddings for scientific documents
   - *Relevance*: Fine-tune Sentence-Transformers on arXiv papers (Phase 2)

3. **"Intelligent Scientific Literature Explorer using Machine Learning (ISLE)"**
   - Jani et al. (2025) | arXiv:2512.12760
   - Addresses: End-to-end semantic search for scientific literature
   - *Relevance*: Your MVP implements this with free tools

4. **"Not too long do read: Evaluating LLM-generated extreme scientific summaries"**
   - Lyu & Ke (2025) | arXiv:2512.23206
   - Addresses: Quality evaluation of AI-generated paper summaries
   - *Relevance*: Validate summary quality in Week 9

5. **"Temporal Graph Neural Network-Powered Paper Recommendation on Dynamic Citation Networks"**
   - Shen et al. (2024) | AAAI
   - Addresses: Using citation networks for recommendations
   - *Relevance*: Phase 2 feature (temporal dynamics)

6. **"Citation Recommendation using Deep Canonical Correlation Analysis"**
   - McNamara & Ramlan (2025) | SIGIR 2025
   - Addresses: Deep learning for citation prediction
   - *Relevance*: Advanced Phase 2 capability

---

## Project Architecture

### System Design (MVP - Enhanced)

```
┌─────────────────────────────────────────────────────────────┐
│                      FRONTEND (React)                       │
│  • Search papers by semantic meaning                        │
│  • View all 5 insights + metadata                           │
│  • Filter by date, field, problem type                      │
│  • Browse research gaps to identify future work             │
└────────────────────┬────────────────────────────────────────┘
                     │ (HTTP/JSON)
┌────────────────────▼────────────────────────────────────────┐
│                  BACKEND (FastAPI)                          │
│  • REST API endpoints                                       │
│  • Semantic search (FAISS query)                            │
│  • Deep paper analysis retrieval                            │
│  • Research gap browsing                                    │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
┌───────▼─────────────────┐    ┌─────────▼──────────┐
│  PostgreSQL DB          │    │ FAISS Vector Index │
│  • Metadata             │    │ • Embeddings       │
│  • Summaries            │    │ • Similarity search│
│  • Problems/Gaps        │    │                    │
│  • Future Work          │    │                    │
│  • Limitations          │    │                    │
└────────────────────────┘    └────────────────────┘
        ▲                        ▲
        │                        │
┌───────┴────────────────────────┴───────────────────┐
│      Advanced Data Processing Pipeline             │
│  arXiv API → Parse → Embed → Store                │
│  Ollama/Mistral 7B → Extract 5 Deep Insights      │
│  • Summary + Problem + Gaps + Future Work         │
└────────────────────────────────────────────────────┘
```

**Key Difference**: System now extracts **5 actionable insights** per paper, not just summaries.

### Tech Stack Summary

| Layer | Technology | Why Free | Cost |
|-------|-----------|----------|------|
| **LLM** | Mistral 7B (via Ollama) | Open-source, MIT licensed | $0 |
| **Embeddings** | Sentence-Transformers | Open-source | $0 |
| **Vector Search** | FAISS | Facebook AI, open-source | $0 |
| **Database** | PostgreSQL | Open-source RDBMS | $0 |
| **Backend Framework** | FastAPI | Open-source async framework | $0 |
| **Frontend** | React.js | Open-source JavaScript library | $0 |
| **Containerization** | Docker | Open-source | $0 |
| **Data Source** | arXiv API | Public API, free access | $0 |
| **Hosting** | Fly.io / Railway / Self-hosted | Free tier or self-host | $0-5/mo |

---

## Month 1: Foundation (Weeks 1-4)

### Goals for Month 1
- ✅ Set up development environment (Ollama, PostgreSQL, Python)
- ✅ Build arXiv data scraper
- ✅ Create database schema
- ✅ Implement data ingestion pipeline
- ✅ Generate embeddings infrastructure

---

### Week 1: Environment Setup & arXiv Scraper

**Theme**: Local environment, tooling, data source connection

#### Deliverables:
- [ ] Install Ollama + Mistral 7B (verify working)
- [ ] Install PostgreSQL (local or Docker)
- [ ] Initialize Python project (Poetry/pip)
- [ ] Create arXiv API scraper (Python)
- [ ] Fetch first 100 papers successfully

#### Tasks:
1. **Install Ollama** (5 min)
   - Download from ollama.ai
   - Run: `ollama pull mistral`
   - Verify: `ollama run mistral "Hello"` (should respond)
   - Keep running in background

2. **Set up PostgreSQL** (30 min)
   - Option A: Docker: `docker run -e POSTGRES_PASSWORD=postgres -d postgres`
   - Option B: Local installation
   - Create database: `createdb paper_analyzer`

3. **Initialize Python project** (30 min)
   - Structure: `d:\PROJECTS\paper-analyzer\`
   - Create folders: `backend/`, `frontend/`, `data/`, `docs/`
   - `pyproject.toml` with dependencies:
     ```
     requests, feedparser, sqlalchemy, psycopg2-binary,
     sentence-transformers, faiss-cpu, fastapi, uvicorn,
     python-dotenv, pydantic
     ```

4. **Build arXiv scraper** (1-2 hours)
   - Use arXiv API (no authentication needed)
   - Query: `cat:cs.AI` (AI papers) with date range
   - Parse: title, authors, abstract, URL, published date
   - Save to CSV initially (validation before DB)
   - Test: Fetch 100 papers

5. **Git setup**
   - Initialize repo: `git init`
   - Create `.gitignore` (exclude `__pycache__`, `.env`, `data/`, `models/`)
   - First commit: "Week 1: arXiv scraper working"

#### Code Checklist:
```python
# backend/scrapers/arxiv_scraper.py
def fetch_arxiv_papers(query, max_results=100):
    # Query arXiv API
    # Parse XML response
    # Return list of dicts: {title, authors, abstract, url, published}
    pass

# Test: Can you get 100 papers and save to CSV?
```

#### Success Criteria:
- ✅ Ollama running locally, responds to queries
- ✅ PostgreSQL accessible
- ✅ 100 papers scraped and saved
- ✅ Git repo initialized

---

### Week 2: Database Schema & Data Ingestion

**Theme**: Data persistence, structured storage

#### Deliverables:
- [ ] PostgreSQL schema designed and created
- [ ] Data ingestion pipeline (CSV → DB)
- [ ] 5,000+ papers in database
- [ ] Basic data validation

#### Tasks:
1. **Design database schema** (1 hour)
   ```sql
   -- Papers table
   CREATE TABLE papers (
       id SERIAL PRIMARY KEY,
       arxiv_id VARCHAR UNIQUE,
       title VARCHAR,
       abstract TEXT,
       authors TEXT[],
       published_date DATE,
       url VARCHAR,
       created_at TIMESTAMP DEFAULT NOW()
   );

   -- Embeddings table (for Week 3)
   CREATE TABLE embeddings (
       id SERIAL PRIMARY KEY,
       paper_id INT REFERENCES papers(id),
       embedding VECTOR(384),
       created_at TIMESTAMP DEFAULT NOW()
   );

   -- Summaries table (for Week 5)
   CREATE TABLE summaries (
       id SERIAL PRIMARY KEY,
       paper_id INT REFERENCES papers(id),
       summary TEXT,
       problem_statement TEXT,
       research_gaps TEXT,
       future_work TEXT,
       generated_at TIMESTAMP
   );
   ```

2. **Install pgvector extension** (optional for Week 2, needed Week 3)
   ```sql
   CREATE EXTENSION IF NOT EXISTS vector;
   ```

3. **Build data ingestion** (1-2 hours)
   - SQLAlchemy ORM models
   - Batch insert from CSV
   - Handle duplicates (arxiv_id unique constraint)
   - Log errors/validation failures

4. **Scrape & ingest larger dataset** (2-3 hours)
   - Increase to 5,000 papers
   - Multiple categories: `cs.AI`, `cs.LG`, `cs.CL`, `stat.ML`
   - Verify data quality

5. **Git commit**
   - Commit: "Week 2: Database schema, 5k papers ingested"

#### Code Checklist:
```python
# backend/models.py (SQLAlchemy ORM)
class Paper(Base):
    __tablename__ = "papers"
    id, arxiv_id, title, abstract, authors, published_date, url, created_at

class Embedding(Base):
    __tablename__ = "embeddings"
    id, paper_id, embedding, created_at

class Summary(Base):
    __tablename__ = "summaries"
    id, paper_id, summary, generated_at

# backend/ingestion.py
def ingest_papers_from_csv(filepath):
    # Read CSV, create Paper objects, insert to DB
    pass
```

#### Success Criteria:
- ✅ PostgreSQL schema created with all tables
- ✅ 5,000+ papers in database
- ✅ No duplicate arxiv_ids
- ✅ Query papers: `SELECT COUNT(*) FROM papers;` → ~5000

---

### Week 3: Embeddings & Vector Search Setup

**Theme**: Semantic understanding, similarity search

#### Deliverables:
- [ ] Sentence-Transformers model loaded
- [ ] Embeddings generated for 5,000 papers
- [ ] FAISS index built
- [ ] Similarity search tested

#### Tasks:
1. **Load Sentence-Transformers model** (30 min)
   - Model: `all-MiniLM-L6-v2` (22M params, fast, good quality)
   - Loads locally, no internet needed
   - Outputs 384-dimensional vectors

2. **Generate embeddings for all papers** (3-4 hours)
   - Embed paper titles + abstracts combined
   - Batch process (avoid memory overload)
   - Store in PostgreSQL (pgvector) + FAISS index
   - Time: ~0.2 sec per paper = 1000 papers = 3.5 min

   ```python
   # backend/embeddings.py
   from sentence_transformers import SentenceTransformer
   
   model = SentenceTransformer('all-MiniLM-L6-v2')
   
   for paper in papers:
       text = f"{paper.title}. {paper.abstract}"
       embedding = model.encode(text)  # 384-dim vector
       # Store in DB
   ```

3. **Build FAISS index** (1 hour)
   - Create index from embeddings
   - Save to disk: `data/faiss_index.bin`
   - Enable similarity search: `index.search(query_embedding, k=10)`

4. **Test similarity search** (1 hour)
   - Query: "machine learning optimization"
   - Return top-10 similar papers
   - Manual validation (do results make sense?)

5. **Git commit**
   - Commit: "Week 3: Embeddings generated, FAISS index built"

#### Code Checklist:
```python
# backend/vector_search.py
class VectorDB:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.faiss_index = load_faiss_index('data/faiss_index.bin')
    
    def search(self, query, top_k=10):
        query_vec = self.model.encode(query)
        distances, indices = self.faiss_index.search(query_vec, top_k)
        return indices  # Return paper IDs
```

#### Success Criteria:
- ✅ Embeddings generated for all 5,000 papers
- ✅ FAISS index created and searchable
- ✅ Similarity search returns relevant results
- ✅ Response time < 1 sec per query

---

### Week 4: FastAPI Backend & First Endpoints

**Theme**: API layer, server infrastructure

#### Deliverables:
- [ ] FastAPI server running
- [ ] `/search` endpoint (semantic search)
- [ ] `/papers` endpoint (get paper details)
- [ ] `/api/docs` Swagger documentation
- [ ] CORS enabled for frontend

#### Tasks:
1. **Create FastAPI app** (1 hour)
   ```python
   # backend/main.py
   from fastapi import FastAPI
   from fastapi.middleware.cors import CORSMiddleware
   
   app = FastAPI(title="Paper Analyzer API")
   
   # Enable CORS for frontend
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["*"],
       allow_credentials=True,
       allow_methods=["*"],
       allow_headers=["*"],
   )
   ```

2. **Implement endpoints** (2-3 hours)
   ```python
   @app.get("/search")
   async def semantic_search(query: str, top_k: int = 10):
       # Query FAISS
       # Return top papers with metadata
       return {"papers": [...]}
   
   @app.get("/papers/{paper_id}")
   async def get_paper(paper_id: int):
       # Fetch from DB
       return paper_metadata
   
   @app.get("/health")
   async def health_check():
       return {"status": "healthy"}
   ```

3. **Add Pydantic models** (1 hour)
   - Request/response schemas
   - Type validation

4. **Test endpoints** (1-2 hours)
   - Use Postman or `curl`
   - Test `/search`, `/papers/{id}`, `/health`
   - Verify CORS headers

5. **Git commit**
   - Commit: "Week 4: FastAPI backend with search endpoint"

#### Code Checklist:
```python
# backend/schemas.py (Pydantic)
class PaperResponse(BaseModel):
    id: int
    title: str
    authors: List[str]
    abstract: str
    url: str
    published_date: date

class SearchResponse(BaseModel):
    papers: List[PaperResponse]
    query: str
    count: int
```

#### Success Criteria:
- ✅ FastAPI running on `http://localhost:8000`
- ✅ `/search?query=machine+learning` returns results
- ✅ `/papers/1` returns paper metadata
- ✅ Swagger docs accessible at `/docs`
- ✅ Response time < 1 sec per request

---

## Month 1 Summary

| Week | Deliverable | Status |
|------|-------------|--------|
| 1 | Ollama + arXiv scraper | ✅ |
| 2 | PostgreSQL + 5k papers | ✅ |
| 3 | Embeddings + FAISS index | ✅ |
| 4 | FastAPI backend | ✅ |

**Checkpoint**: At end of Week 4, you have a working **semantic search backend**. You can search for papers by meaning, not keywords. Frontend/UI coming in Month 3.

---

## Month 2: Intelligence Layer (Weeks 5-9)

### Goals for Month 2
- ✅ Integrate Mistral 7B for paper summarization
- ✅ Build summarization pipeline
- ✅ Add metadata enrichment
- ✅ Implement caching & optimization
- ✅ Expand dataset to 10,000+ papers

---

### Week 5: Ollama Integration & Deep Paper Analysis

**Theme**: LLM integration, AI-powered research insights extraction

#### Deliverables:
- [ ] Ollama API integration tested
- [ ] Paper analysis endpoint working (extracts 5 insights)
- [ ] 100 papers analyzed (quality check)
- [ ] All insights stored in DB

#### Tasks:
1. **Connect to Ollama & Extract 5 Insights** (2-3 hours)
   - Summary: What is this paper about? (2-3 sentences)
   - Problem: What problem does it solve?
   - Limitations: What are the research gaps/limitations?
   - Future Work: How can these gaps be solved?

2. **Create analysis endpoint** (1-2 hours)
   ```python
   @app.post("/analyze/{paper_id}")
   async def analyze_paper(paper_id: int):
       # Extract all 5 insights
       # Store in DB
       return {"summary", "problem", "limitations", "future_work"}
   ```

3. **Batch analyze papers** (2-3 hours)
   - Process 100 papers
   - Monitor Ollama memory/CPU
   - Store all insights in DB
   - Time: 100 papers × 15 sec = 1500 sec = ~25 min

4. **Quality validation** (1-2 hours)
   - Read 10 random papers' analyses
   - Check: Are insights accurate? Relevant? Actionable?
   - Iterate on prompts if needed

5. **Git commit**
   - Commit: "Week 5: Ollama integration, deep paper analysis with 5 insights"

#### Key Enhancement:
Each paper now has:
- ✅ Summary
- ✅ Problem Statement
- ✅ Research Gaps/Limitations
- ✅ Future Work Suggestions
- ✅ Actionable insights for researchers

#### Success Criteria:
- ✅ Ollama responding to requests
- ✅ 100 papers fully analyzed (all 5 insights extracted)
- ✅ All insights stored in PostgreSQL
- ✅ Analysis quality acceptable (manual check)
- ✅ Avg analysis time: 15-20 sec per paper

---

### Week 6: Caching & Performance Optimization

**Theme**: Speed, efficiency, scalability

#### Deliverables:
- [ ] Redis caching layer
- [ ] Search results cached
- [ ] Summaries cached (no re-generation)
- [ ] API response time < 500 ms

#### Tasks:
1. **Add Redis** (1 hour)
   - Docker: `docker run -d redis:latest`
   - Python client: `redis`

2. **Cache search results** (1-2 hours)
   ```python
   # backend/cache.py
   import redis
   
   cache = redis.Redis(host='localhost', port=6379)
   
   @app.get("/search")
   async def semantic_search(query: str, top_k: int = 10):
       cache_key = f"search:{query}:{top_k}"
       
       # Check cache
       cached = cache.get(cache_key)
       if cached:
           return json.loads(cached)
       
       # Perform search
       results = faiss_search(query, top_k)
       
       # Cache for 24 hours
       cache.setex(cache_key, 86400, json.dumps(results))
       return results
   ```

3. **Cache summaries** (1 hour)
   - Skip re-generation if summary exists
   - Reduce Ollama load

4. **Benchmark & optimize** (1-2 hours)
   - Measure: Search time before/after caching
   - Target: < 500 ms for cached queries, < 2 sec for new queries

5. **Git commit**
   - Commit: "Week 6: Redis caching, performance optimized"

#### Code Checklist:
- Cache key strategy: `search:{query}:{top_k}`
- Cache TTL: 24 hours
- Monitor cache hit rate

#### Success Criteria:
- ✅ Redis running
- ✅ Search response time < 500 ms (cached)
- ✅ No duplicate summary generation
- ✅ Cache hit rate > 70%

---

### Week 7: Data Expansion & Metadata Enrichment

**Theme**: Scale, enrichment, categorization

#### Deliverables:
- [ ] Dataset expanded to 10,000 papers
- [ ] Field/category classification added
- [ ] Publication frequency analysis
- [ ] Search filters implemented

#### Tasks:
1. **Expand dataset** (2-3 hours)
   - Scrape multiple arXiv categories:
     - `cs.AI` (Artificial Intelligence)
     - `cs.LG` (Machine Learning)
     - `cs.CL` (Computation & Language / NLP)
     - `stat.ML` (Machine Learning / Statistics)
     - `cs.NE` (Neural & Evolutionary Computing)
   - Target: 10,000 unique papers
   - Time: Depends on API rate limits (~1 request/sec)

2. **Add metadata columns** (1 hour)
   ```sql
   ALTER TABLE papers ADD COLUMN category VARCHAR;
   ALTER TABLE papers ADD COLUMN citation_count INT DEFAULT 0;
   ALTER TABLE papers ADD COLUMN keywords TEXT[];
   ```

3. **Categorize papers** (1 hour)
   - Add category from arXiv
   - Optional: Use keyword extraction (simple NLP)

4. **Create filterable endpoints** (1-2 hours)
   ```python
   @app.get("/search")
   async def semantic_search(
       query: str,
       category: Optional[str] = None,
       year_from: Optional[int] = None,
       year_to: Optional[int] = None,
       top_k: int = 10
   ):
       # Combine semantic search + filters
       pass
   ```

5. **Git commit**
   - Commit: "Week 7: Dataset expanded to 10k, metadata enriched"

#### Success Criteria:
- ✅ 10,000+ papers in database
- ✅ Papers tagged by category
- ✅ Filter endpoints working
- ✅ Metadata complete (title, abstract, date, category, etc.)

---

### Week 8: Advanced Search Features

**Theme**: UX improvement, query sophistication

#### Deliverables:
- [ ] Autocomplete suggestions
- [ ] Multi-field search (title + abstract + keywords)
- [ ] Sort by relevance / date / popularity
- [ ] Search analytics (logging)

#### Tasks:
1. **Implement autocomplete** (1-2 hours)
   - Return top 10 queries similar to user input
   - Use embeddings + FAISS
   - Cache popular queries

2. **Multi-field search** (1 hour)
   ```python
   # Combine title, abstract, keywords in embedding
   text = f"{paper.title} {paper.abstract} {' '.join(paper.keywords)}"
   embedding = model.encode(text)
   ```

3. **Add sorting options** (1 hour)
   ```python
   @app.get("/search")
   async def semantic_search(
       query: str,
       sort_by: str = "relevance"  # relevance | date | popularity
   ):
       pass
   ```

4. **Log searches** (1 hour)
   - Create `search_log` table
   - Track: query, results, timestamp, user_id (optional)
   - Analyze trends later

5. **Git commit**
   - Commit: "Week 8: Advanced search features, autocomplete"

#### Success Criteria:
- ✅ Autocomplete suggestions working
- ✅ Multi-field search functional
- ✅ Sorting by relevance/date working
- ✅ Search analytics logged

---

### Week 9: Testing & Quality Assurance

**Theme**: Validation, reliability, documentation

#### Deliverables:
- [ ] Unit tests written (80%+ code coverage)
- [ ] Integration tests passing
- [ ] Summary quality evaluation
- [ ] API documentation complete
- [ ] Bug fixes & optimization

#### Tasks:
1. **Write unit tests** (2-3 hours)
   ```python
   # tests/test_embeddings.py
   def test_embedding_generation():
       text = "machine learning"
       embedding = model.encode(text)
       assert len(embedding) == 384
   
   def test_similarity_search():
       results = faiss_search("deep learning", k=10)
       assert len(results) <= 10
   
   # tests/test_api.py
   def test_search_endpoint():
       response = client.get("/search?query=AI")
       assert response.status_code == 200
   ```

2. **Integration tests** (1-2 hours)
   - Test full pipeline: Query → Search → Return results
   - Test summarization pipeline

3. **Evaluate summary quality** (1-2 hours)
   - Sample 20 random papers
   - Grade summaries: 1-5 stars
   - Average score should be > 3.5

4. **Documentation** (1-2 hours)
   - API docs (Swagger auto-generated)
   - Setup guide (Ollama, PostgreSQL, etc.)
   - Architecture diagram
   - README.md for backend

5. **Bug fixes & optimization** (1-2 hours)
   - Fix any issues found
   - Optimize slow queries

6. **Git commit**
   - Commit: "Week 9: Tests added, documentation complete"

#### Code Checklist:
```python
# tests/conftest.py (pytest fixtures)
@pytest.fixture
def test_db():
    # Setup test database
    yield db
    # Teardown

@pytest.fixture
def test_client():
    return TestClient(app)
```

#### Success Criteria:
- ✅ 80%+ code coverage
- ✅ All tests passing
- ✅ Summary quality score > 3.5/5
- ✅ API documentation complete
- ✅ Zero critical bugs

---

## Month 2 Summary

| Week | Deliverable | Status |
|------|-------------|--------|
| 5 | Ollama + summarization | ✅ |
| 6 | Caching & optimization | ✅ |
| 7 | 10k papers + filters | ✅ |
| 8 | Advanced search features | ✅ |
| 9 | Testing & QA | ✅ |

**Checkpoint**: At end of Week 9, you have a **fully functional backend API** with:
- Semantic search (FAISS)
- AI-generated summaries (Mistral 7B)
- Filtering & sorting
- Caching & optimization
- Full test coverage

**Next**: Build the frontend UI in Month 3!

---

## Month 3: UI & Deployment (Weeks 10-13)

### Goals for Month 3
- ✅ Build React frontend
- ✅ Connect frontend to backend API
- ✅ Deploy to cloud (Fly.io/Railway)
- ✅ Docker containerization
- ✅ Final testing & polish

---

### Week 10: Frontend Setup & Search Interface

**Theme**: User interface, React components

#### Deliverables:
- [ ] React app scaffolded
- [ ] Search page with input + results
- [ ] Paper detail page
- [ ] Responsive design (mobile-friendly)

#### Tasks:
1. **Create React app** (30 min)
   ```bash
   npx create-react-app frontend
   cd frontend
   npm install axios react-router-dom
   ```

2. **Build search page** (2-3 hours)
   ```jsx
   // frontend/src/pages/SearchPage.jsx
   import { useState } from 'react';
   import axios from 'axios';
   
   export default function SearchPage() {
       const [query, setQuery] = useState('');
       const [results, setResults] = useState([]);
       
       const handleSearch = async () => {
           const response = await axios.get(
               'http://localhost:8000/search',
               { params: { query, top_k: 20 } }
           );
           setResults(response.data.papers);
       };
       
       return (
           <div>
               <input 
                   value={query}
                   onChange={(e) => setQuery(e.target.value)}
                   placeholder="Search papers..."
               />
               <button onClick={handleSearch}>Search</button>
               <ul>
                   {results.map(paper => (
                       <li key={paper.id}>
                           <h3>{paper.title}</h3>
                           <p>{paper.abstract}</p>
                       </li>
                   ))}
               </ul>
           </div>
       );
   }
   ```

3. **Build paper detail page** (1-2 hours)
   - Show full metadata
   - Display summary
   - Link to arXiv

4. **Add navigation** (1 hour)
   - React Router
   - Home → Search → Details pages

5. **Styling** (2-3 hours)
   - Use CSS or Tailwind CSS
   - Mobile responsive
   - Dark mode optional

6. **Git commit**
   - Commit: "Week 10: React frontend, search interface"

#### Code Structure:
```
frontend/
├── src/
│   ├── pages/
│   │   ├── SearchPage.jsx
│   │   ├── DetailPage.jsx
│   │   └── HomePage.jsx
│   ├── components/
│   │   ├── SearchBar.jsx
│   │   ├── PaperCard.jsx
│   │   └── Filters.jsx
│   ├── services/
│   │   └── api.js (axios client)
│   └── App.jsx
└── package.json
```

#### Success Criteria:
- ✅ React app running on `localhost:3000`
- ✅ Search page functional
- ✅ Results display correctly
- ✅ Responsive on mobile/tablet
- ✅ Connected to backend API

---

### Week 11: Advanced UI Features & Polish

**Theme**: User experience, refinement, interactivity

#### Deliverables:
- [ ] Filter UI (by category, year, relevance)
- [ ] Loading states & error handling
- [ ] Pagination / infinite scroll
- [ ] Paper favorites / bookmarks
- [ ] Share functionality

#### Tasks:
1. **Add filters** (1-2 hours)
   ```jsx
   // frontend/src/components/Filters.jsx
   export default function Filters({ onFilterChange }) {
       const [category, setCategory] = useState('');
       const [yearFrom, setYearFrom] = useState(2020);
       
       return (
           <div>
               <select value={category} onChange={...}>
                   <option>All Categories</option>
                   <option>cs.AI</option>
                   <option>cs.LG</option>
               </select>
               <input type="range" min={2010} max={2026} />
           </div>
       );
   }
   ```

2. **Loading states** (1 hour)
   - Show spinner while fetching
   - Error messages if API fails
   - Retry button

3. **Pagination** (1 hour)
   - Fetch next page of results
   - Or: Infinite scroll (load more on scroll)

4. **Local storage** (1 hour)
   - Save favorite papers
   - Save search history
   - Persist user preferences

5. **Share buttons** (30 min)
   - Share to Twitter/LinkedIn
   - Copy paper link

6. **Git commit**
   - Commit: "Week 11: Advanced UI features, polish"

#### Success Criteria:
- ✅ Filters working correctly
- ✅ Loading states visible
- ✅ Error handling graceful
- ✅ Pagination/infinite scroll functional
- ✅ Favorites/bookmarks persisted

---

### Week 12: Docker & Cloud Deployment

**Theme**: Containerization, production deployment

#### Deliverables:
- [ ] Dockerfile for backend
- [ ] Dockerfile for frontend
- [ ] docker-compose.yml for full stack
- [ ] Deployed to Fly.io or Railway
- [ ] Domain/public URL working

#### Tasks:
1. **Create backend Dockerfile** (30 min)
   ```dockerfile
   # backend/Dockerfile
   FROM python:3.10-slim
   WORKDIR /app
   COPY pyproject.toml .
   RUN pip install -e .
   COPY . .
   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```

2. **Create frontend Dockerfile** (30 min)
   ```dockerfile
   # frontend/Dockerfile
   FROM node:18-alpine AS build
   WORKDIR /app
   COPY package*.json .
   RUN npm install
   COPY . .
   RUN npm run build
   
   FROM nginx:alpine
   COPY --from=build /app/build /usr/share/nginx/html
   EXPOSE 80
   CMD ["nginx", "-g", "daemon off;"]
   ```

3. **Create docker-compose.yml** (1 hour)
   ```yaml
   # docker-compose.yml
   version: '3.8'
   services:
     backend:
       build: ./backend
       ports:
         - "8000:8000"
       environment:
         DATABASE_URL: postgresql://postgres:postgres@db:5432/paper_analyzer
       depends_on:
         - db
         - ollama
     
     frontend:
       build: ./frontend
       ports:
         - "3000:3000"
     
     db:
       image: postgres:15
       environment:
         POSTGRES_PASSWORD: postgres
       volumes:
         - db_data:/var/lib/postgresql/data
     
     ollama:
       image: ollama/ollama:latest
       ports:
         - "11434:11434"
   
   volumes:
     db_data:
   ```

4. **Deploy to Fly.io** (1-2 hours)
   ```bash
   # Install flyctl
   curl -L https://fly.io/install.sh | sh
   
   # Login & deploy
   flyctl auth login
   flyctl launch  # Creates fly.toml
   flyctl deploy
   ```
   
   OR **Deploy to Railway** (simpler):
   - Push to GitHub
   - Connect to Railway
   - Railway auto-deploys

5. **Set environment variables** (30 min)
   - Database URL (Railway PostgreSQL)
   - Ollama URL (use local PC or cloud instance)
   - API keys (none needed, but structure for future)

6. **Test deployed app** (1 hour)
   - Visit public URL
   - Test search functionality
   - Verify summaries work

7. **Git commit**
   - Commit: "Week 12: Docker containers, deployed to cloud"

#### Success Criteria:
- ✅ Docker containers build successfully
- ✅ docker-compose up works locally
- ✅ App deployed to Fly.io / Railway
- ✅ Public URL accessible
- ✅ All features working in production

---

### Week 13: Final Testing, Documentation & Presentation

**Theme**: Quality, knowledge transfer, showcase

#### Deliverables:
- [ ] End-to-end testing completed
- [ ] User documentation (README, setup guide)
- [ ] Architecture documentation
- [ ] GitHub repo organized
- [ ] Project presentation ready

#### Tasks:
1. **End-to-end testing** (2-3 hours)
   - Test complete user flow: Search → View → Save → Share
   - Test on different browsers/devices
   - Load testing (100+ concurrent users? → Use k6 or Apache JMeter)
   - Performance profiling

2. **Documentation** (2-3 hours)
   ```markdown
   # README.md
   - Project overview
   - Features
   - Tech stack
   - Installation (local development)
   - Deployment (cloud)
   - API documentation (link to Swagger)
   - Contributing guidelines
   
   # docs/ARCHITECTURE.md
   - System design diagram
   - Component descriptions
   - Data flow
   - Database schema
   
   # docs/SETUP.md
   - Prerequisites
   - Step-by-step setup (Ollama, PostgreSQL, etc.)
   - Troubleshooting
   
   # docs/RESEARCH.md
   - Related papers (Liu et al., Jani et al., etc.)
   - How this project differs from competitors
   - Future work
   ```

3. **Git repository organization** (1 hour)
   ```
   paper-analyzer/
   ├── README.md (main overview)
   ├── docs/
   │   ├── ARCHITECTURE.md
   │   ├── SETUP.md
   │   ├── RESEARCH.md
   │   └── API.md
   ├── backend/
   │   ├── main.py
   │   ├── models.py
   │   ├── schemas.py
   │   ├── llm/
   │   ├── vector_search/
   │   ├── scrapers/
   │   ├── Dockerfile
   │   └── pyproject.toml
   ├── frontend/
   │   ├── src/
   │   ├── package.json
   │   └── Dockerfile
   ├── docker-compose.yml
   ├── .gitignore
   └── LICENSE (MIT)
   ```

4. **Create presentation** (2-3 hours)
   - 10-15 min slide deck or demo video
   - Problem statement
   - Solution overview
   - Key features
   - Tech stack
   - Results/metrics
   - Live demo
   - Future work

5. **Final bug fixes & polish** (1-2 hours)
   - Address any remaining issues
   - Optimize last-mile performance
   - Clean up code

6. **Git final commit**
   - Commit: "Week 13: Documentation, final testing, ready for submission"
   - Create release tag: `v1.0.0`

7. **Optional: GitHub Pages or personal blog**
   - Write project writeup
   - Include results, learnings, future work

#### Success Criteria:
- ✅ All tests passing (unit + integration + E2E)
- ✅ Documentation complete & comprehensive
- ✅ GitHub repo clean & organized
- ✅ Deployment working smoothly
- ✅ Presentation ready
- ✅ Project feels polished & professional

---

## Month 3 Summary

| Week | Deliverable | Status |
|------|-------------|--------|
| 10 | React frontend, search UI | ✅ |
| 11 | Advanced features, polish | ✅ |
| 12 | Docker, cloud deployment | ✅ |
| 13 | Testing, documentation, ready | ✅ |

**Final Result**: You have a **production-ready, fully deployed Research Paper Analyzer** with:
- ✅ Semantic search (FAISS)
- ✅ AI-generated summaries (Mistral 7B)
- ✅ Beautiful React UI
- ✅ Full-stack deployed to cloud
- ✅ Complete documentation
- ✅ Ready for portfolio/CV

---

## How We Differ From Competitors

### Semantic Scholar (by AI2)
| Aspect | Semantic Scholar | Your Project |
|--------|-----------------|--------------|
| **Cost** | Free, but limited API access | 100% free, unlimited API |
| **Deployment** | Cloud-only | Local or cloud |
| **Local LLM** | No | Yes (Mistral 7B) |
| **Summarization** | Limited | Full AI summaries |
| **Open Source** | No | Yes |
| **Data Privacy** | Depends on APIs | Full control, local |
| **Customization** | Limited | Full control |

### Connected Papers
| Aspect | Connected Papers | Your Project |
|--------|-----------------|--------------|
| **Citation Graph** | Yes (excellent) | Phase 2 feature |
| **Semantic Search** | Limited | Advanced (FAISS) |
| **AI Summaries** | No | Yes (Mistral) |
| **Open Source** | No | Yes |
| **Free Deployment** | Limited | Full |

### OpenAlex
| Aspect | OpenAlex | Your Project |
|--------|----------|--------------|
| **Data Coverage** | 474M works | 10k papers (expandable) |
| **Semantic Search** | No | Yes |
| **AI Summaries** | No | Yes (Mistral) |
| **Local Deployment** | No | Yes |
| **Recommendation** | Limited | Yes (Phase 2) |

### Key Unique Advantages
1. **Local LLM** (Mistral 7B) = No API costs, privacy, offline
2. **Semantic Search** = Find papers by meaning, not keywords
3. **Free & Open Source** = Full transparency, customizable
4. **Self-Hosted** = Full control over data, no vendor lock-in
5. **Summarization** = Instant TLDR for every paper

---

## Git Repository Structure

```
paper-analyzer/
├── .github/
│   └── workflows/
│       ├── tests.yml (run tests on push)
│       └── deploy.yml (auto-deploy to Fly.io)
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── config.py
│   ├── llm/
│   │   └── ollama_client.py
│   ├── vector_search/
│   │   └── faiss_search.py
│   ├── scrapers/
│   │   └── arxiv_scraper.py
│   ├── ingestion/
│   │   └── pipeline.py
│   ├── tests/
│   │   ├── test_api.py
│   │   ├── test_embeddings.py
│   │   └── conftest.py
│   ├── Dockerfile
│   ├── pyproject.toml
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── SearchPage.jsx
│   │   │   ├── DetailPage.jsx
│   │   │   └── HomePage.jsx
│   │   ├── components/
│   │   │   ├── SearchBar.jsx
│   │   │   ├── PaperCard.jsx
│   │   │   ├── Filters.jsx
│   │   │   └── Footer.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.jsx
│   ├── package.json
│   ├── Dockerfile
│   └── README.md
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SETUP.md
│   ├── RESEARCH.md
│   └── API.md
├── docker-compose.yml
├── .gitignore
├── README.md
├── LICENSE
└── .env.example
```

### .gitignore
```
# Python
__pycache__/
*.pyc
*.pyo
.venv/
env/
venv/
.pytest_cache/

# Node
node_modules/
dist/
build/
.env.local

# Database
*.db
*.sqlite

# Data
data/
*.csv

# Models
*.bin
*.pkl

# IDE
.vscode/
.idea/
*.swp
*.swo

# Environment
.env
.env.local
.env.*.local

# Ollama
ollama_models/

# FAISS
*.faiss
```

---

## Deployment & Testing

### Local Development Testing

**Week 1-4 (Backend)**:
```bash
# Terminal 1: Ollama
ollama serve

# Terminal 2: PostgreSQL (already running from Step 2)
docker ps  # Verify it's running

# Terminal 3: Backend
cd paper-analyzer/backend
venv\Scripts\activate
uv pip install -e .
python -m pytest tests/
uvicorn main:app --reload

# Test in browser/Postman
curl http://localhost:8000/search?query=machine+learning
```

**Week 10-13 (Full Stack)**:
```bash
# Terminal 1: Full stack
docker-compose up

# Terminal 2: Run tests
cd backend
pytest tests/

# Test in browser
http://localhost:3000
```

### Cloud Deployment Checklist

- [ ] Docker images build without errors
- [ ] Environment variables configured (DATABASE_URL, etc.)
- [ ] Database migrations run
- [ ] Secrets stored safely (not in code)
- [ ] CORS headers set correctly
- [ ] SSL/TLS enabled
- [ ] Logs aggregated (optional)
- [ ] Monitoring set up (optional)
- [ ] Domain/custom URL configured
- [ ] Backup strategy for database
- [ ] Rate limiting enabled (optional)

### Performance Benchmarks (Target)

| Metric | Target | Tool |
|--------|--------|------|
| Search latency (cached) | < 500 ms | Postman / curl |
| Search latency (new) | < 2 sec | Postman / curl |
| Summarization time | 10-15 sec/paper | Python timer |
| API uptime | > 99% | Uptimerc / Pingdom |
| Frontend load time | < 2 sec | Lighthouse |
| Concurrent users | 100+ | k6 load testing |

---

## Risk Mitigation

### Risk 1: Ollama Memory Issues
**Issue**: Mistral 7B crashes or slows down  
**Mitigation**:
- Monitor memory usage: `ollama ps`
- Switch to smaller model: Mistral 3B
- Batch summarization (queue) instead of real-time
- Use cloud GPU if available

### Risk 2: arXiv API Rate Limits
**Issue**: API throttles requests  
**Mitigation**:
- Implement exponential backoff
- Cache responses
- Scrape during off-peak hours
- Use multiple API sources (Semantic Scholar, PubMed)

### Risk 3: PostgreSQL Performance
**Issue**: Database slow with 10k+ papers  
**Mitigation**:
- Add indexes: `CREATE INDEX idx_published_date ON papers(published_date)`
- Use connection pooling (pgBouncer)
- Archive old data if needed

### Risk 4: FAISS Index Size
**Issue**: Vector index becomes large (10k papers = ~100 MB)  
**Mitigation**:
- Use FAISS compression (PQ index)
- Use cloud storage for index
- Rebuild index weekly (off-peak)

### Risk 5: Cold Start Latency
**Issue**: First query is slow because models load  
**Mitigation**:
- Pre-warm models on startup
- Keep Ollama running (don't stop between queries)
- Use cached results

---

## Summary

You now have a **detailed 3-month roadmap** to build a production-ready **Research Paper Analyzer** that:

✅ Solves a real problem (researchers can't find papers easily)  
✅ Uses only free tools (Mistral 7B, FAISS, PostgreSQL)  
✅ Is fully deployable (Docker, Fly.io/Railway)  
✅ Showcases full-stack skills (Python, React, DevOps)  
✅ Is research-backed (cite Liu et al., Jani et al., etc.)  
✅ Stands out from competitors (local LLM + semantic search + open source)

**Week 1 should start with**:
1. Install Ollama + Mistral 7B
2. Build arXiv scraper
3. Set up PostgreSQL
4. First commit to GitHub

**Good luck!** 🚀

---

## Appendix: Useful Commands & Resources

### Install Ollama
```bash
# macOS
brew install ollama
ollama pull mistral

# Linux
curl https://ollama.ai/install.sh | sh
ollama pull mistral

# Windows (download from ollama.ai)
# Then: ollama pull mistral
```

### Setup PostgreSQL
```bash
# Docker (easiest)
docker run --name postgres -e POSTGRES_PASSWORD=postgres -d -p 5432:5432 postgres:15

# Connect
psql -h localhost -U postgres -d postgres
CREATE DATABASE paper_analyzer;
```

### Setup Python Project (with uv)
```bash
cd backend
uv venv venv
venv\Scripts\activate  # Windows
uv pip install -e .
```

### Setup React
```bash
npx create-react-app frontend
cd frontend
npm install axios react-router-dom
```

### Deploy to Fly.io
```bash
flyctl auth login
flyctl launch
flyctl deploy
```

### Deploy to Railway
```
1. Push to GitHub
2. Visit railway.app
3. Connect GitHub repo
4. Railway auto-deploys
```

### Useful Libraries
```
Python Backend:
- FastAPI: Modern async web framework
- SQLAlchemy: ORM for database
- Sentence-Transformers: Embeddings
- FAISS: Vector similarity search
- Requests: HTTP client for arXiv

Frontend:
- React: UI framework
- Axios: HTTP client
- React Router: Navigation
- Tailwind CSS: Styling (optional)

DevOps:
- Docker: Containerization
- Docker Compose: Multi-container management
- Pytest: Testing
```

### Free Learning Resources
- Sentence-Transformers Docs: https://www.sbert.net/
- FAISS Tutorial: https://github.com/facebookresearch/faiss
- FastAPI Tutorial: https://fastapi.tiangolo.com/
- arXiv API: https://arxiv.org/api/help/
- React Docs: https://react.dev/

---

**Now you're ready to start Week 1! Good luck building this awesome project!** 🎉

