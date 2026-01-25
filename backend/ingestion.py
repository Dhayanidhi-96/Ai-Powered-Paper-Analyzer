"""
Data Ingestion Pipeline
Loads papers from CSV into PostgreSQL database
"""

import os
import pandas as pd
from sqlalchemy.exc import IntegrityError
from database.db_connection import get_db_session
from models import Paper
from datetime import datetime

def ingest_papers_from_csv(csv_filepath):
    """
    Load papers from CSV file into database
    
    Args:
        csv_filepath: Path to CSV file with paper data
        
    Returns:
        dict: Statistics about ingestion (inserted, duplicates, errors)
    """
    print("=" * 60)
    print("📥 Data Ingestion Pipeline")
    print("=" * 60)
    
    print(f"\n📂 Reading CSV file: {csv_filepath}")
    try:
        df = pd.read_csv(csv_filepath)
        print(f"✅ Loaded {len(df)} papers from csv")
    except Exception as e:
        print(f"❌ Error reading CSV: {e}")
        return None

    # Get database session
    db = get_db_session()
    
    #stat
    stats = {
        'total' : len(df),
        'inserted' : 0,
        'duplicates':0,
        'errors':0
    }

    print(f"\n💾 Inserting papers into database...")

    for idx, row in df.iterrows():
        try:
            authors = row['authors'].split(',') if isinstance(row['authors'], str) else []

            published_date = pd.to_datetime(row['published_date']).date()

            #create paper object
            paper = Paper(
                arxiv_id = row['arxiv_id'],
                title = row['title'],
                abstract=row['abstract'],
                authors=authors,
                published_date = published_date,
                url = row['url'],
                category = row.get('category', 'cs.AI')
            )

            db.add(paper)
            db.commit()
            stats['inserted'] += 1

            if (idx +1) % 100 == 0:
                print(f"Processed {idx +1} papers...")

        except IntegrityError as e:
            db.rollback()
            stats['duplicates'] += 1

        except Exception as e:
            db.rollback()
            stats['errors'] += 1
            print(f"   ⚠️  Error on row {idx}: {e}")

    db.close()
     # Print summary
    print("\n" + "=" * 60)
    print("📊 Ingestion Summary")
    print("=" * 60)
    print(f"   Total papers in CSV: {stats['total']}")
    print(f"   ✅ Successfully inserted: {stats['inserted']}")
    print(f"   ⏭️  Duplicates skipped: {stats['duplicates']}")
    print(f"   ❌ Errors: {stats['errors']}")
    print("=" * 60)

    return stats

if __name__ == "__main__":
    # Example usage
    csv_file = "scrapers/data/papers.csv"
    ingest_papers_from_csv(csv_file)