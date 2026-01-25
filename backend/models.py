"""
SQLAlchemy ORM Models
Defines database tables as Python classes
"""

from sqlalchemy import Column, Integer, String, Text, Date, TIMESTAMP, ForeignKey, ARRAY, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Paper(Base):
    """Research paper metadata from arXiv"""
    __tablename__ = "papers"
    
    id = Column(Integer, primary_key=True)
    arxiv_id = Column(String(50), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    abstract = Column(Text, nullable=False)
    authors = Column(ARRAY(Text), nullable=False)
    published_date = Column(Date, nullable=False, index=True)
    url = Column(String(255), nullable=False)
    category = Column(String(100), index=True)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    embedding = relationship("Embedding", back_populates="paper", uselist=False)
    summary = relationship("Summary", back_populates="paper", uselist=False)
    
    def __repr__(self):
        return f"<Paper(id={self.id}, arxiv_id='{self.arxiv_id}', title='{self.title[:50]}...')>"


class Embedding(Base):
    """Vector embeddings for semantic search"""
    __tablename__ = "embeddings"
    
    id = Column(Integer, primary_key=True)
    paper_id = Column(Integer, ForeignKey('papers.id', ondelete='CASCADE'), unique=True, nullable=False)
    embedding_text = Column(Text, nullable=False)  # Will store as JSON string for now
    model_name = Column(String(100), default='all-MiniLM-L6-v2')
    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    
    # Relationship
    paper = relationship("Paper", back_populates="embedding")
    
    def __repr__(self):
        return f"<Embedding(id={self.id}, paper_id={self.paper_id}, model='{self.model_name}')>"


class Summary(Base):
    """AI-generated paper summaries and insights"""
    __tablename__ = "summaries"
    
    id = Column(Integer, primary_key=True)
    paper_id = Column(Integer, ForeignKey('papers.id', ondelete='CASCADE'), unique=True, nullable=False)
    summary = Column(Text, nullable=False)
    problem_statement = Column(Text)
    research_gaps = Column(Text)
    future_work = Column(Text)
    model_name = Column(String(100), default='mistral-7b')
    generated_at = Column(TIMESTAMP, default=datetime.utcnow)
    
    # Relationship
    paper = relationship("Paper", back_populates="summary")
    
    def __repr__(self):
        return f"<Summary(id={self.id}, paper_id={self.paper_id})>"