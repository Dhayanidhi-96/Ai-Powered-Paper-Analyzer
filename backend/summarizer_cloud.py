import os
import json
import time
from groq import Groq
from database.db_connection import get_db_session
from models import Paper, Summary
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("❌ ERROR: GROQ_API_KEY is not set in your .env file!")
    print("Please get a free API key from https://console.groq.com")
    print("Then add this line to backend/.env: GROQ_API_KEY=your_key_here")
    exit(1)

client = Groq(api_key=GROQ_API_KEY)

def analyze_paper_cloud(abstract):
    prompt = f"""Analyze this research paper abstract and provide:
1. SUMMARY: A 2-3 sentence summary of what this paper is about.
2. PROBLEM: What specific problem does this paper solve?
3. RESEARCH_GAPS: What are the limitations or research gaps?
4. FUTURE_WORK: How can these gaps be addressed in future research?

Abstract: {abstract}

Respond ONLY with a valid JSON object matching this exact format:
{{"summary": "...", "problem": "...", "research_gaps": "...", "future_work": "..."}}
"""
    # LLaMA 3.1 8B is blazing fast on Groq!
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
        response_format={"type": "json_object"}  # Guarantees perfect JSON
    )
    
    return json.loads(completion.choices[0].message.content)

def batch_analyze_cloud(limit=10000):
    session = get_db_session()

    # Find papers that don't have a summary yet
    existing_ids = {s.paper_id for s in session.query(Summary.paper_id).all()}
    papers = session.query(Paper).filter(~Paper.id.in_(existing_ids)).limit(limit).all()

    if not papers:
        print("✅ All papers already have summaries!")
        session.close()
        return

    print(f"☁️ Found {len(papers)} papers to process using Groq Cloud API.")
    print("🚀 Starting ultra-fast analysis...\n")

    success = 0
    for i, paper in enumerate(papers):
        print(f"[{i+1}/{len(papers)}] Analyzing: {paper.title[:60]}...")
        
        # Max retries for rate limits
        for attempt in range(5):
            try:
                result = analyze_paper_cloud(paper.abstract)
                summary = Summary(
                    paper_id=paper.id,
                    summary=result.get("summary", ""),
                    problem_statement=result.get("problem", ""),
                    research_gaps=result.get("research_gaps", ""),
                    future_work=result.get("future_work", ""),
                    model_name="groq_llama3"
                )
                session.add(summary)
                session.commit()
                success += 1
                
                # Small sleep to respect free-tier Groq rate limits (30 Requests per Minute = ~ 1 request every 2 seconds)
                time.sleep(2.1) 
                break # break out of retry loop on success
                
            except Exception as e:
                err_str = str(e).lower()
                if "rate limit" in err_str or "429" in err_str:
                    wait = 5 * (attempt + 1)
                    print(f"  ⏱️ Rate limit hit. Waiting {wait} seconds...")
                    time.sleep(wait)
                else:
                    print(f"  ❌ Error: {e}")
                    session.rollback()
                    break # break loop if it's a non-rate limit error

    print(f"\n✅ Done! Analyzed {success}/{len(papers)} papers via Cloud.")
    session.close()

if __name__ == "__main__":
    # We can target up to 10k papers here, it will automatically handle rate limits!
    batch_analyze_cloud(limit=10500)
