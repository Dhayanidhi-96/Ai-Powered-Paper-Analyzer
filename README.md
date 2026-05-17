


<div align="center">

# 🔬 Paper Analyzer

### AI-Powered Research Paper Discovery & Semantic Search

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react&logoColor=black)](https://react.dev)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
[![FAISS](https://img.shields.io/badge/FAISS-1.7.4-FF6F00?style=flat-square&logo=meta&logoColor=white)](https://github.com/facebookresearch/faiss)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)

**Search 13,000+ AI research papers by meaning, not keywords. Get AI-powered insights on every paper — locally, privately, for free.**

[Features](#-features) · [Demo](#-demo) · [Quick Start](#-quick-start) · [API Docs](#-api-reference) · [Architecture](#-architecture)

</div>

---

## 📸 Demo

| Semantic Search | AI Insights Panel | Reading List |
|:-:|:-:|:-:|
| Search by natural language query | 4-tab AI analysis per paper | Drag-and-drop bookmarks |
| Filters: category, year, sort | Summary · Problem · Gaps · Future Work | Persisted in localStorage |

---

## ✨ Features

- 🔍 **Semantic Search** — Find papers by meaning using FAISS vector similarity (not keyword matching)
- 🤖 **AI Paper Analysis** — Each paper gets 4 deep insights extracted by an LLM:
  - **Summary** — What is this paper about?
  - **Problem** — What problem does it solve?
  - **Research Gaps** — What are its limitations?
  - **Future Work** — How can gaps be addressed?
- 🎛️ **Smart Filters** — Filter by category (`cs.AI`, `cs.LG`, `cs.CL`, `stat.ML`, `cs.NE`, `cs.CV`), year range, and sort order
- 💡 **Autocomplete** — Real-time title suggestions as you type
- 🌓 **Dark / Light Mode** — Fully themed UI with smooth toggle
- 📌 **Reading List** — Drag papers into a persistent reading list (saved locally)
- ⚡ **Redis Caching** — Sub-500ms responses for cached queries
- 🔒 **Privacy-First** — 100% local processing, no data sent to third parties (when using Ollama)
- 💰 **Zero Cost** — Built entirely on open-source, free tools

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────┐
│              React Frontend (Vite)                │
│  SearchBar · FilterBar · PapersTable · AIInsights│
└──────────────────────┬───────────────────────────┘
                       │  HTTP / JSON
┌──────────────────────▼───────────────────────────┐
│              FastAPI Backend                      │
│  /search · /autocomplete · /papers · /stats       │
└──────────┬───────────────────────┬───────────────┘
           │                       │
    ┌──────▼──────┐        ┌───────▼──────┐
    │ PostgreSQL  │        │ FAISS Index  │
    │ 13,192 papers│        │ 13,192 vectors│
    │ + Summaries │        │ 384-dim      │
    └─────────────┘        └──────────────┘
           ▲
    ┌──────┴──────────────────────────────┐
    │       Data Pipeline                 │
    │  arXiv API → CSV → PostgreSQL       │
    │  Sentence-Transformers → FAISS      │
    │  Ollama/Mistral OR Groq/LLaMA → DB │
    └─────────────────────────────────────┘
```

### Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18 + Vite | UI framework |
| **Backend** | FastAPI + Uvicorn | REST API server |
| **Database** | PostgreSQL 15 | Paper metadata + AI summaries |
| **Vector Search** | FAISS (`faiss-cpu`) | Semantic similarity search |
| **Embeddings** | `all-MiniLM-L6-v2` | 384-dim sentence embeddings |
| **LLM (local)** | Ollama + Qwen2.5/Mistral | Offline paper analysis |
| **LLM (cloud)** | Groq API + LLaMA 3.1 8B | Fast cloud-based analysis |
| **Caching** | Redis | Query result caching |
| **ORM** | SQLAlchemy 2.0 | Database models |
| **Data Source** | arXiv API | Open-access research papers |

---

## 🚀 Quick Start

### Prerequisites

Make sure you have the following installed:

- [Python 3.10+](https://python.org)
- [Node.js 18+](https://nodejs.org)
- [PostgreSQL 15](https://postgresql.org/download/)
- [Ollama](https://ollama.ai) *(optional — for local LLM)*
- [Redis](https://redis.io) *(optional — caching still degrades gracefully without it)*

---

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/paper-analyzer.git
cd paper-analyzer
```

---

### 2. Configure Environment Variables

```bash
# Copy the example env file
cp backend/.env.example backend/.env
```

Edit `backend/.env` with your database credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=paper_analyzer
DB_USER=postgres
DB_PASSWORD=your_password

# Optional: for cloud-based summarization
GROQ_API_KEY=your_groq_api_key_here
```

> Get a free Groq API key at [console.groq.com](https://console.groq.com) — the free tier supports ~10,000 requests/day.

---

### 3. Set Up PostgreSQL Database

```bash
# Connect to PostgreSQL and create the database
psql -U postgres -c "CREATE DATABASE paper_analyzer;"

# Run the migration scripts
psql -U postgres -d paper_analyzer -f backend/database/migrations/001_create_papers_table.sql
psql -U postgres -d paper_analyzer -f backend/database/migrations/002_create_embeddings_table.sql
psql -U postgres -d paper_analyzer -f backend/database/migrations/003_create_summaries_table.sql
```

---

### 4. Set Up the Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -e .
```

---

### 5. Load the Paper Dataset

```bash
# Fetch papers from arXiv (takes ~10-15 min for 12,000 papers)
python scrapers/arxiv_scraper.py

# Ingest papers from CSV into PostgreSQL
python ingestion.py

# Generate sentence embeddings and build FAISS index
python generate_embeddings.py
python build_faiss_index.py
```

> **Shortcut**: If you already have `faiss_index.index` and `paper_ids.npy` in the `backend/` folder, skip directly to Step 6.

---

### 6. Generate AI Summaries *(optional but recommended)*

**Option A: Cloud (Fast — recommended for first run)**
```bash
# Uses Groq API — processes 10k papers in ~6 hours (rate limited)
python summarizer_cloud.py
```

**Option B: Local (Private — requires Ollama)**
```bash
# First, install and run Ollama
ollama pull qwen2.5:1.5b
ollama serve

# Then run the local summarizer
python summarizer.py
```

---

### 7. Start the Backend API

```bash
# From the backend/ directory
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be live at `http://localhost:8000`  
Interactive docs: `http://localhost:8000/docs`

---

### 8. Start the Frontend

```bash
# Open a new terminal
cd frontend

# Install dependencies
npm install

# Start the dev server
npm run dev
```

The app will open at **`http://localhost:5173`** 🎉

---

## 📡 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | API status and version |
| `GET` | `/health` | Health check (FAISS + Redis status) |
| `GET` | `/search` | Semantic paper search |
| `GET` | `/autocomplete` | Title autocomplete suggestions |
| `GET` | `/categories` | All categories with paper counts |
| `GET` | `/papers/{id}` | Get single paper by ID |
| `GET` | `/papers/{id}/summary` | Get AI-generated insights for a paper |
| `GET` | `/stats` | Database statistics |

### Search Endpoint Parameters

```
GET /search?query=transformer attention&top_k=10&category=cs.AI&year_from=2024&year_to=2026&sort_by=relevance
```

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `query` | `string` | *required* | Natural language search query |
| `top_k` | `int` | `10` | Number of results (max 100) |
| `category` | `string` | `null` | Filter: `cs.AI`, `cs.LG`, `cs.CL`, `stat.ML`, `cs.NE`, `cs.CV` |
| `year_from` | `int` | `null` | Filter papers published from this year |
| `year_to` | `int` | `null` | Filter papers published until this year |
| `sort_by` | `string` | `relevance` | Sort: `relevance` or `date` |

### Example Response

```json
{
  "query": "transformer attention mechanism",
  "count": 10,
  "from_cache": false,
  "filters": { "category": "cs.AI", "year_from": 2024, "sort_by": "relevance" },
  "papers": [
    {
      "id": 1042,
      "arxiv_id": "/abs/2401.12345",
      "title": "Flash Attention 3: Fast and Memory-Efficient...",
      "authors": ["Tri Dao", "Albert Gu"],
      "abstract": "We present FlashAttention-3...",
      "category": "cs.AI",
      "published_date": "2024-07-09",
      "url": "https://arxiv.org/abs/2401.12345",
      "distance": 0.182
    }
  ]
}
```

---

## 📂 Project Structure

```
paper-analyzer/
├── backend/
│   ├── api/
│   │   ├── main.py              # FastAPI app + all endpoints
│   │   └── schemas.py           # Pydantic request/response models
│   ├── database/
│   │   ├── db_connection.py     # SQLAlchemy engine + session
│   │   └── migrations/          # SQL schema files
│   ├── scrapers/
│   │   └── arxiv_scraper.py     # arXiv API fetcher
│   ├── tests/
│   │   ├── conftest.py          # Pytest fixtures
│   │   ├── test_api.py          # API integration tests
│   │   └── test_embeddings.py   # FAISS + embedding tests
│   ├── models.py                # SQLAlchemy ORM models
│   ├── ingestion.py             # CSV → PostgreSQL pipeline
│   ├── generate_embeddings.py   # Sentence-Transformer embeddings
│   ├── build_faiss_index.py     # FAISS index builder
│   ├── summarizer.py            # Local LLM summarizer (Ollama)
│   ├── summarizer_cloud.py      # Cloud LLM summarizer (Groq)
│   ├── cache.py                 # Redis cache layer
│   ├── faiss_index.index        # Pre-built vector index (binary)
│   ├── paper_ids.npy            # FAISS index → DB ID mapping
│   └── pyproject.toml           # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx       # Top navigation bar
│   │   │   ├── SearchBar.jsx    # Search input + autocomplete
│   │   │   ├── FilterBar.jsx    # Category, year, sort filters
│   │   │   ├── PapersTable.jsx  # Results table + drag-to-list
│   │   │   ├── AIInsights.jsx   # 4-tab AI analysis panel
│   │   │   ├── ReadingList.jsx  # Bookmarked papers sidebar
│   │   │   └── StatsBar.jsx     # Live database stats
│   │   ├── App.jsx              # Root component + state
│   │   ├── api.js               # Axios API client
│   │   └── index.css            # Global styles + CSS variables
│   ├── package.json
│   └── vite.config.js
├── data/
│   └── papers.csv               # Raw scraped paper data
├── docs/                        # Architecture & setup docs
├── .gitignore
└── README.md
```

---

## 🧪 Running Tests

```bash
cd backend

# Activate your virtual environment first
venv\Scripts\activate   # Windows
source venv/bin/activate # macOS/Linux

# Run all tests
pytest tests/ -v

# Run only API tests
pytest tests/test_api.py -v

# Run only embedding tests
pytest tests/test_embeddings.py -v
```

Expected output:
```
tests/test_api.py::test_root_endpoint         PASSED ✅
tests/test_api.py::test_health_endpoint       PASSED ✅
tests/test_api.py::test_search_basic          PASSED ✅
tests/test_api.py::test_search_with_filter    PASSED ✅
tests/test_api.py::test_autocomplete          PASSED ✅
tests/test_api.py::test_search_caching        PASSED ✅
tests/test_embeddings.py::test_model_loads    PASSED ✅
tests/test_embeddings.py::test_faiss_search   PASSED ✅
```

---

## 📊 Dataset

| Metric | Value |
|--------|-------|
| **Total Papers** | 13,192 |
| **Categories** | 6 (`cs.AI`, `cs.LG`, `cs.CL`, `stat.ML`, `cs.NE`, `cs.CV`) |
| **Data Source** | arXiv Open API |
| **Date Range** | 2020 – 2026 |
| **FAISS Index Size** | ~20 MB |
| **Embedding Model** | `all-MiniLM-L6-v2` (384-dim) |

---

## ⚡ Performance

| Operation | Target | Actual |
|-----------|--------|--------|
| Semantic search (cached) | < 500 ms | ~50 ms |
| Semantic search (new query) | < 2 sec | ~300 ms |
| Autocomplete suggestions | < 200 ms | ~100 ms |
| AI summary retrieval | < 500 ms | ~100 ms |
| Frontend initial load | < 2 sec | ~800 ms |

---

## 🤝 How to Contribute

1. Fork this repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "feat: add my feature"`
4. Push to your branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- [arXiv](https://arxiv.org) — for providing open access to research papers
- [FAISS](https://github.com/facebookresearch/faiss) by Meta AI — vector similarity search
- [Sentence-Transformers](https://www.sbert.net/) — semantic embeddings
- [Ollama](https://ollama.ai) — local LLM inference
- [Groq](https://groq.com) — ultra-fast cloud LLM API
- Research inspiration: Liu et al. (2025), Jani et al. (2025), Liang et al. (2026)

---

<div align="center">

Built with ❤️ as a full-stack AI engineering portfolio project  
**Star ⭐ this repo if you found it useful!**

</div>
