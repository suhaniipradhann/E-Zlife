# tools/google_search.py

import os
import requests

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GOOGLE_CX = os.getenv("GOOGLE_CX")

def google_search(query: str, num_results: int = 5):
    """Perform a Google Custom Search and return results."""
    if not GOOGLE_API_KEY or not GOOGLE_CX:
        return [{"error": "Google API key or CX not set."}]

    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": GOOGLE_API_KEY,
        "cx": GOOGLE_CX,
        "q": query,
        "num": num_results
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        return [{"error": f"Google Search Error: {response.text}"}]

    data = response.json()
    results = []

    for item in data.get("items", []):
        results.append({
            "title": item.get("title"),
            "snippet": item.get("snippet"),
            "link": item.get("link")
        })

    return results
