"""
AI Paper Summarizer using Ollama/Mistral 7B
Extracts 5 key insights from each paper
"""
import requests
import json
import re
from database.db_connection import get_db_session
from models import Paper, Summary

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_paper(abstract):
    prompt = f"""Analyze this research paper abstract and provide:
1. SUMMARY: A 2-3 sentence summary of what this paper is about.
2. PROBLEM: What specific problem does this paper solve?
3. RESEARCH_GAPS: What are the limitations or research gaps?
4. FUTURE_WORK: How can these gaps be addressed in future research?

Abstract: {abstract}

Respond in this exact JSON format:
{{"summary": "...", "problem": "...", "research_gaps": "...", "future_work": "..."}}
"""
    response = requests.post(OLLAMA_URL, json={
        "model": "qwen2.5:1.5b",
        "prompt": prompt,
        "stream": False
    })

    data = response.json()

    # Debug: show actual keys if "response" is missing
    if "response" not in data:
        print(f"  ⚠️ Unexpected response keys: {list(data.keys())}")
        print(f"  ⚠️ Full response: {data}")
        raise KeyError("response")

    text = data["response"]

    # Safely extract JSON block (Mistral sometimes adds extra text)
    start = text.find("{")
    end = text.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError(f"No JSON found in response: {text[:200]}")

    json_str = text[start:end]

    # Clean invalid escape sequences that small models sometimes produce
    def parse_json_robust(s):
        try:
            return json.loads(s)
        except json.JSONDecodeError:
            # Remove invalid escape sequences (e.g. \i, \e, \s, \p)
            cleaned = re.sub(r'\\([^"\\/bfnrtu0-9])', r'\1', s)
            try:
                return json.loads(cleaned)
            except json.JSONDecodeError:
                # Last resort: extract values with regex
                result = {}
                for key in ['summary', 'problem', 'research_gaps', 'future_work']:
                    match = re.search(rf'"{key}"\s*:\s*"(.*?)"(?:\s*[,}}])', cleaned, re.DOTALL)
                    if match:
                        result[key] = match.group(1).strip()
                if result:
                    return result
                raise

    return parse_json_robust(json_str)


def batch_analyze(limit=100):
    session = get_db_session()

    # Only pick papers that DON'T have a summary yet
    existing_ids = {s.paper_id for s in session.query(Summary.paper_id).all()}
    papers = session.query(Paper).filter(~Paper.id.in_(existing_ids)).limit(limit).all()

    if not papers:
        print("✅ All papers already have summaries!")
        session.close()
        return

    print(f"📝 Found {len(papers)} papers without summaries. Starting analysis...\n")

    success = 0
    for i, paper in enumerate(papers):
        print(f"Analyzing paper {i+1}/{len(papers)}: {paper.title[:60]}...")
        try:
            result = analyze_paper(paper.abstract)
            summary = Summary(
                paper_id=paper.id,
                summary=result.get("summary", ""),
                problem_statement=result.get("problem", ""),
                research_gaps=result.get("research_gaps", ""),
                future_work=result.get("future_work", ""),
                model_name="mistral"
            )
            session.add(summary)
            session.commit()
            success += 1
        except Exception as e:
            print(f"  ❌ Error: {e}")
            session.rollback()

    print(f"\n✅ Done! Analyzed {success}/{len(papers)} papers.")
    session.close()



if __name__ == "__main__":
    batch_analyze(limit=100)