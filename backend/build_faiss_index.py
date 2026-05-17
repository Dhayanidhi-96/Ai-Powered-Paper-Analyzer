"""
Build FAISS index from database embeddings
"""
import json
import numpy as np
import faiss
from database.db_connection import get_db_session
from models import Embedding
from tqdm import tqdm

INDEX_PATH = "faiss_index.index"
EMBEDDING_DIM = 384

def build_index():
    """Build FAISS index from all embeddings in database"""
    
    print("=" * 60)
    print("🔨 FAISS Index Builder")
    print("=" * 60)
    
    db = get_db_session()

    print("\n📊 Fetching embeddings from database...")
    embedding_data = db.query(Embedding).all()
    total_embeddings = len(embedding_data)
    print(f"✅ Found {total_embeddings} embeddings")

    if total_embeddings == 0:
        print("❌ No embeddings found. Run generate_embeddings.py first!")
        return

    print("\n🔄 Converting embeddings to numpy array...")
    embedding_vectors = []
    paper_ids = []

    for embedding in tqdm(embedding_data, desc="Loading embeddings"):
        vector = json.loads(embedding.embedding_text)
        embedding_vectors.append(vector)
        paper_ids.append(embedding.paper_id)

    embedding_matrix = np.array(embedding_vectors).astype('float32')
    
    print(f"✅ Embedding matrix shape: {embedding_matrix.shape}")
    print("\n🏗️ Building FAISS index...")
    index = faiss.IndexFlatL2(EMBEDDING_DIM)
    index.add(embedding_matrix)
    print(f"✅ Index built with {index.ntotal} vectors")
    
    print(f"\n💾 Saving index to {INDEX_PATH}...")
    faiss.write_index(index, INDEX_PATH)
    
    # Save paper_ids mapping
    paper_ids_path = 'paper_ids.npy'
    np.save(paper_ids_path, np.array(paper_ids))
    print(f"✅ Saved paper IDs to {paper_ids_path}")
    
    print("\n" + "=" * 60)
    print("📊 FAISS Index Build Summary")
    print("=" * 60)
    print(f"   Total vectors indexed: {index.ntotal}")
    print(f"   Embedding dimension: {EMBEDDING_DIM}")
    print(f"   Index file: {INDEX_PATH}")
    print(f"   Paper IDs file: {paper_ids_path}")
    print("=" * 60)
    
    db.close()
if __name__ == "__main__":
    build_index()