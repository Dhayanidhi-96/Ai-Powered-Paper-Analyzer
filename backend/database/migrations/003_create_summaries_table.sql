-- Migration 003: Create summaries table
CREATE TABLE IF NOT EXISTS summaries (
    id SERIAL PRIMARY KEY,
    paper_id INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    summary TEXT NOT NULL,
    problem_statement TEXT,
    research_gaps TEXT,
    future_work TEXT,
    model_name VARCHAR(100) DEFAULT 'mistral-7b',
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(paper_id)
);
CREATE INDEX idx_summaries_paper_id ON summaries(paper_id);