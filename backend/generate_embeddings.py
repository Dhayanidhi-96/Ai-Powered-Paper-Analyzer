"""
Generate embeddings for all papers in database
Uses Sentence-Transformers (all-MiniLM-L6-v2) to create 384-dim vectors
"""

import json
from sentence_transformers import SentenceTransformer
from database.db_connection import get_db_session
from models import Paper, Embedding
from tqdm import tqdm

MODEL_NAME = 'all-MiniLM-L6-v2'

def generate_embeddings():
    """Generate embeddings for all papers without embeddings"""
    
    print("=" * 60)
    print("🧠 Embedding Generation Pipeline")
    print("=" * 60)

    #load model
    print(f"\n📦 Loading model: {MODEL_NAME}")
    model = SentenceTransformer(MODEL_NAME)
    print(f"✅ Model loaded (embedding dimension: {model.get_sentence_embedding_dimension()})")

    db = get_db_session()

    print("\n🔍 Fetching papers without embeddings")
    papers_without_embeddings = db.query(Paper).outerjoin(Embedding).filter(Embedding.id == None).all()
    total_papers = len(papers_without_embeddings)
    print(f"✅ Found {total_papers} papers without embeddings")

    if total_papers == 0:
        print("\nNo papers without embeddings found. Exiting...")
        return

    print(f"\n💾 Generating embeddings...")

    success_count = 0
    error_count = 0

    for paper in tqdm(papers_without_embeddings, desc="Processing papers"):
        try:
            text = f"{paper.title}\n{paper.abstract}"
            embedding_vector = model.encode(text)

            embedding_json = json.dumps(embedding_vector.tolist())
            
            embedding = Embedding(
                paper_id = paper.id,
                embedding_text = embedding_json,
                model_name = MODEL_NAME
            )

            db.add(embedding)
            db.commit()
            success_count += 1
            
        except Exception as e:
            db.rollback()
            error_count += 1
            print(f"\n⚠️  Error on paper {paper.id}: {e}")
    
    db.close()
    # Summary
    print("\n" + "=" * 60)
    print("📊 Embedding Generation Summary")
    print("=" * 60)
    print(f"   Total papers processed: {total_papers}")
    print(f"   ✅ Successfully embedded: {success_count}")
    print(f"   ❌ Errors: {error_count}")
    print("=" * 60)
if __name__ == "__main__":
    generate_embeddings()
            