"""
Redis Cache Layer
Caches search results and paper summaries
"""
import redis
import json

# Connect to Redis
cache_client = redis.Redis(host='localhost', port=6379, decode_responses=True)

def get_cache(key: str):
    """Get cached value by key. Returns None if not found."""
    try:
        value = cache_client.get(key)
        if value:
            return json.loads(value)
        return None
    except Exception as e:
        print(f"Cache GET error: {e}")
        return None

def set_cache(key: str, value, ttl: int = 86400):
    """Set cache value with TTL (default 24 hours)."""
    try:
        cache_client.setex(key, ttl, json.dumps(value))
    except Exception as e:
        print(f"Cache SET error: {e}")

def delete_cache(key: str):
    """Delete a cache entry."""
    try:
        cache_client.delete(key)
    except Exception as e:
        print(f"Cache DELETE error: {e}")

def is_cache_running():
    """Check if Redis is running."""
    try:
        cache_client.ping()
        return True
    except:
        return False
