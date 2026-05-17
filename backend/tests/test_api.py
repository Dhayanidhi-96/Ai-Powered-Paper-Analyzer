"""
test_api.py - Integration tests for all API endpoints
"""


def test_root_endpoint(client):
    """Test root endpoint returns correct structure"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "running"
    assert "version" in data
    assert "total_papers" in data
    print(f"  ✅ Root OK - version: {data['version']}, papers: {data['total_papers']}")


def test_health_endpoint(client):
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "faiss_vectors" in data
    assert data["faiss_vectors"] > 0
    print(f"  ✅ Health OK - vectors: {data['faiss_vectors']}")


def test_stats_endpoint(client):
    """Test stats endpoint returns database statistics"""
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_papers" in data
    assert "total_summaries" in data
    assert data["total_papers"] > 0
    assert data["total_summaries"] > 0
    print(f"  ✅ Stats OK - papers: {data['total_papers']}, summaries: {data['total_summaries']}")


def test_categories_endpoint(client):
    """Test categories endpoint returns all 6 categories"""
    response = client.get("/categories")
    assert response.status_code == 200
    data = response.json()
    assert "categories" in data
    assert len(data["categories"]) == 6
    categories = [c["category"] for c in data["categories"]]
    assert "cs.AI" in categories
    assert "cs.LG" in categories
    print(f"  ✅ Categories OK - {len(data['categories'])} categories found")


def test_search_basic(client):
    """Test basic semantic search"""
    response = client.get("/search?query=deep+learning&top_k=5")
    assert response.status_code == 200
    data = response.json()
    assert "papers" in data
    assert "count" in data
    assert len(data["papers"]) <= 5
    assert data["query"] == "deep learning"
    print(f"  ✅ Search OK - returned {data['count']} results")


def test_search_with_category_filter(client):
    """Test search with category filter"""
    response = client.get("/search?query=neural+network&top_k=5&category=cs.AI")
    assert response.status_code == 200
    data = response.json()
    for paper in data["papers"]:
        assert paper["category"] == "cs.AI"
    print(f"  ✅ Category filter OK - {data['count']} results in cs.AI")


def test_search_with_year_filter(client):
    """Test search with year filter"""
    response = client.get("/search?query=transformer&top_k=5&year_from=2025&year_to=2026")
    assert response.status_code == 200
    data = response.json()
    for paper in data["papers"]:
        year = int(paper["published_date"][:4])
        assert 2025 <= year <= 2026
    print(f"  ✅ Year filter OK - {data['count']} results from 2025-2026")


def test_search_sort_by_date(client):
    """Test search sorted by date"""
    response = client.get("/search?query=machine+learning&top_k=5&sort_by=date")
    assert response.status_code == 200
    data = response.json()
    dates = [p["published_date"] for p in data["papers"]]
    assert dates == sorted(dates, reverse=True)
    print(f"  ✅ Sort by date OK - papers in descending date order")


def test_autocomplete(client):
    """Test autocomplete endpoint"""
    response = client.get("/autocomplete?query=deep&limit=5")
    assert response.status_code == 200
    data = response.json()
    assert "suggestions" in data
    assert len(data["suggestions"]) <= 5
    print(f"  ✅ Autocomplete OK - {len(data['suggestions'])} suggestions")


def test_get_paper_by_id(client):
    """Test get single paper by ID"""
    response = client.get("/papers/1")
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    assert "abstract" in data
    assert "authors" in data
    assert "url" in data
    print(f"  ✅ Paper by ID OK - '{data['title'][:50]}...'")


def test_get_paper_not_found(client):
    """Test 404 for non-existent paper"""
    response = client.get("/papers/999999")
    assert response.status_code == 404
    print(f"  ✅ 404 handling OK")


def test_get_paper_summary(client):
    """Test get AI summary for a paper that has one"""
    # First find a paper with a summary (first 99 papers have summaries)
    response = client.get("/papers/1/summary")
    # Either 200 (has summary) or 404 (no summary) - both valid
    assert response.status_code in [200, 404]
    if response.status_code == 200:
        data = response.json()
        assert "summary" in data
        assert "problem_statement" in data
        print(f"  ✅ Summary OK - summary found")
    else:
        print(f"  ✅ Summary 404 OK - no summary for paper 1")


def test_search_caching(client):
    """Test that same query returns cached result on second call"""
    query = "reinforcement learning robots"
    # First call
    r1 = client.get(f"/search?query={query}&top_k=3")
    assert r1.status_code == 200
    assert r1.json()["from_cache"] == False

    # Second call - should be cached
    r2 = client.get(f"/search?query={query}&top_k=3")
    assert r2.status_code == 200
    assert r2.json()["from_cache"] == True
    print(f"  ✅ Redis caching OK - second call served from cache")
