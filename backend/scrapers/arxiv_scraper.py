import requests
import feedparser
import csv
from datetime import datetime, timedelta
import os
import time 

ARXIV_API_URL = "http://export.arxiv.org/api/query?"
OUTPUT_DIR = "data" #Save Csv in data/ folder
OUTPUT_FILE = "papers_extended.csv"

CATEGORIES = [
    "cat:cs.AI",
    "cat:cs.LG",
    "cat:cs.CL",
    "cat:stat.ML",
    "cat:cs.NE",
    "cat:cs.CV"
]


MAX_RESULTS = 12000

def fetch_arxiv_papers():
    """
    Fetch papers from arXiv and save to csv
    """
    all_papers = []
    for category in CATEGORIES:
        print(f"Fetching {category}...")

        # Correctly format the search_query parameter for the arXiv API
        search_query_param = f"search_query={category}&start=0&max_results={MAX_RESULTS//len(CATEGORIES)}&sortBy=submittedDate&sortOrder=descending"
        time.sleep(3)
        response = requests.get(ARXIV_API_URL + search_query_param)
        feed = feedparser.parse(response.content)

        #extract paper data
        for entry in feed.entries:
            paper = {
                'arxiv_id': entry.id.split('/abs')[-1],
                'title' : entry.title,
                'authors':','.join([author.name for author in entry.authors]),
                'abstract': entry.summary,
                'published_date':entry.published,
                'url' : entry.id,
                'category': category.replace('cat:', '')
            }
            all_papers.append(paper)

    return all_papers

def save_to_csv(papers):
    """
    save papers to csv file
    """
    os.makedirs(OUTPUT_DIR,exist_ok= True)

    file_path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)

    with open(file_path, "w", newline='', encoding='utf-8') as csvfile:
        fieldnames = ['arxiv_id','title','authors','abstract','published_date','url','category']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(papers)

    print(f"✅ saved {len(papers)} papers to {file_path}")

if __name__ == "__main__":
    print("🔄 Starting arXiv scraper...")
    papers = fetch_arxiv_papers()
    save_to_csv(papers)
    print(f"✅ Done! Fetched {len(papers)} papers")