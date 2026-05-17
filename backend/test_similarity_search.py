"""
Test similarity search using FAISS index
"""
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from database.db_connection import get_db_session
from models import Paper

INDEX_PATH = 'faiss_index.index'
PAPER_IDS_PATH = 'paper_ids.npy'
MODEL_NAME = 'all-MiniLM-L6-v2'

def search_similar_papers(query, top_k=5):
    """
    Search for papers similar to the query
    
    Args:
        query: Search query string
        top_k: Number of results to return
    """
    print("=" * 60)
    print("🔍 Similarity Search Test")
    print("=" * 60)
    print(f"\n📝 Query: {query}")
    print(f"🎯 Retrieving top {top_k} results\n")
    
    # Load model
    print("📦 Loading model...")
    model = SentenceTransformer(MODEL_NAME)
    
    # Load FAISS index
    print("📊 Loading FAISS index...")
    index = faiss.read_index(INDEX_PATH)
    paper_ids = np.load(PAPER_IDS_PATH)
    print(f"✅ Index loaded with {index.ntotal} vectors")
    
    # Generate query embedding
    print("\n🔄 Generating query embedding...")
    query_vector = model.encode([query])
    query_vector = np.array(query_vector, dtype='float32')
    
    # Search
    print("🔍 Searching...")
    distances, indices = index.search(query_vector, top_k)
    
    # Get paper details from database
    db = get_db_session()
    
    print("\n" + "=" * 60)
    print("📊 Search Results")
    print("=" * 60)
    
    for i, (idx, distance) in enumerate(zip(indices[0], distances[0]), 1):
        paper_id = int(paper_ids[idx])
        paper = db.query(Paper).filter(Paper.id == paper_id).first()
        
        print(f"\n{i}. {paper.title}")
        print(f"   📅 Published: {paper.published_date}")
        print(f"   👥 Authors: {', '.join(paper.authors[:3])}{'...' if len(paper.authors) > 3 else ''}")
        print(f"   🏷️  Category: {paper.category}")
        print(f"   📏 Distance: {distance:.4f}")
        print(f"   🔗 URL: {paper.url}")
        print(f"   📄 Abstract: {paper.abstract[:200]}...")
    
    print("\n" + "=" * 60)
    db.close()

if __name__ == "__main__":
    # Test queries
    test_queries = [
        #"deep learning for natural language processing",
        #"web based student performance analysis system using various clustring techniques"
        #"computer vision and image recognition",
        #"reinforcement learning for robotics",
        "Fake job detector using logistic regression  "
    ]
    
    print("\n🧪 Running test queries...\n")
    
    for query in test_queries:
        search_similar_papers(query, top_k=3)
        print("\n" + "=" * 80 + "\n")