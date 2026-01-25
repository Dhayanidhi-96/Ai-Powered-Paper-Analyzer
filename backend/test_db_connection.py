"""
Test database connection
Run this to verify PostgreSQL connection is working
"""

import os
from dotenv import load_dotenv
import psycopg2

# Load environment variables from .env file
load_dotenv()

def test_connection():
    """Test database connection and query tables"""
    
    print("=" * 60)
    print("🔌 Testing Database Connection")
    print("=" * 60)
    
    # Get credentials from .env
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': os.getenv('DB_PORT', '5432'),
        'database': os.getenv('DB_NAME', 'paper_analyzer'),
        'user': os.getenv('DB_USER', 'postgres'),
        'password': os.getenv('DB_PASSWORD', 'postgres')
    }
    
    print(f"\n📋 Connection Details:")
    print(f"   Host: {db_config['host']}")
    print(f"   Port: {db_config['port']}")
    print(f"   Database: {db_config['database']}")
    print(f"   User: {db_config['user']}")
    print(f"   Password: {'*' * len(db_config['password'])}")
    
    try:
        # Connect to database
        print(f"\n🔄 Connecting to database...")
        conn = psycopg2.connect(**db_config)
        print("✅ Connection successful!")
        
        # Create cursor
        cur = conn.cursor()
        
        # Test 1: Check papers table
        print("\n📊 Checking tables...")
        cur.execute("SELECT COUNT(*) FROM papers;")
        papers_count = cur.fetchone()[0]
        print(f"   ✅ papers table: {papers_count} rows")
        
        # Test 2: Check embeddings table
        cur.execute("SELECT COUNT(*) FROM embeddings;")
        embeddings_count = cur.fetchone()[0]
        print(f"   ✅ embeddings table: {embeddings_count} rows")
        
        # Test 3: Check summaries table
        cur.execute("SELECT COUNT(*) FROM summaries;")
        summaries_count = cur.fetchone()[0]
        print(f"   ✅ summaries table: {summaries_count} rows")
        
        # Test 4: List all tables
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            ORDER BY table_name;
        """)
        tables = cur.fetchall()
        
        print(f"\n📋 All tables in database:")
        for table in tables:
            print(f"   • {table[0]}")
        
        # Close connection
        cur.close()
        conn.close()
        
        print("\n" + "=" * 60)
        print("✅ All tests passed! Database is ready!")
        print("=" * 60)
        
        return True
        
    except psycopg2.OperationalError as e:
        print(f"\n❌ Connection failed!")
        print(f"   Error: {str(e)}")
        print("\n💡 Troubleshooting tips:")
        print("   1. Check if PostgreSQL container is running:")
        print("      docker ps")
        print("   2. Verify credentials in backend/.env file")
        print("   3. Make sure database 'paper_analyzer' exists")
        print("   4. Try connecting manually:")
        print(f"      psql -h {db_config['host']} -p {db_config['port']} -U {db_config['user']} -d {db_config['database']}")
        return False
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        return False

if __name__ == "__main__":
    test_connection()
