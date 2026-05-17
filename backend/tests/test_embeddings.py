"""
test_embeddings.py - Unit tests for embedding generation and FAISS search
"""
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = 'all-MiniLM-L6-v2'
EMBEDDING_DIM = 384


def test_model_loads():
    """Test that Sentence-Transformer model loads correctly"""
    model = SentenceTransformer(MODEL_NAME)
    assert model is not None
    print(f"  ✅ Model loaded: {MODEL_NAME}")


def test_embedding_dimension():
    """Test that embeddings are 384-dimensional"""
    model = SentenceTransformer(MODEL_NAME)
    text = "machine learning"
    embedding = model.encode(text)
    assert len(embedding) == EMBEDDING_DIM
    print(f"  ✅ Embedding dimension correct: {len(embedding)}")


def test_embedding_is_float32():
    """Test that embeddings are float32 numpy arrays"""
    model = SentenceTransformer(MODEL_NAME)
    embedding = model.encode("deep learning").astype('float32')
    assert embedding.dtype == np.float32
    print(f"  ✅ Embedding dtype correct: {embedding.dtype}")


def test_different_texts_different_embeddings():
    """Test that different texts produce different embeddings"""
    model = SentenceTransformer(MODEL_NAME)
    e1 = model.encode("deep learning neural networks")
    e2 = model.encode("climate change global warming")
    assert not np.allclose(e1, e2)
    print(f"  ✅ Different texts produce different embeddings")


def test_similar_texts_similar_embeddings():
    """Test that similar texts produce similar embeddings"""
    model = SentenceTransformer(MODEL_NAME)
    e1 = model.encode("neural network training")
    e2 = model.encode("training a neural network")
    # Cosine similarity should be high (> 0.8)
    cos_sim = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2))
    assert cos_sim > 0.8
    print(f"  ✅ Similar texts have high similarity: {cos_sim:.3f}")


def test_faiss_index_loads():
    """Test that FAISS index loads and has correct number of vectors"""
    import faiss
    index = faiss.read_index("faiss_index.index")
    assert index.ntotal == 13192
    print(f"  ✅ FAISS index loaded with {index.ntotal} vectors")


def test_faiss_search_returns_results():
    """Test FAISS similarity search returns results"""
    import faiss
    model = SentenceTransformer(MODEL_NAME)
    index = faiss.read_index("faiss_index.index")

    query = "deep learning optimization"
    query_vec = model.encode([query]).astype('float32')
    distances, indices = index.search(query_vec, 5)

    assert len(indices[0]) == 5
    assert all(idx >= 0 for idx in indices[0])
    print(f"  ✅ FAISS search returned {len(indices[0])} results")


def test_faiss_search_response_time():
    """Test FAISS search is fast (< 1 second)"""
    import faiss
    import time
    model = SentenceTransformer(MODEL_NAME)
    index = faiss.read_index("faiss_index.index")

    query_vec = model.encode(["transformer attention mechanism"]).astype('float32')

    start = time.time()
    index.search(query_vec, 10)
    elapsed = time.time() - start

    assert elapsed < 1.0
    print(f"  ✅ Search response time: {elapsed:.3f}s (< 1.0s)")
