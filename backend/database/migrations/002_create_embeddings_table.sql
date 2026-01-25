-- Migration 002: Create embeddings table
-- Note: pgvector extension needed (we'll install later in Week 3)
CREATE TABLE IF NOT EXISTS embeddings (
    id SERIAL PRIMARY KEY,
    paper_id INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    embedding_text TEXT NOT NULL,
    model_name VARCHAR(100) DEFAULT 'all-MiniLM-L6-v2',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(paper_id)
);
CREATE INDEX idx_embeddings_paper_id ON embeddings(paper_id);