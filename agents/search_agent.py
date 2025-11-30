# agents/search_agent.py

from tools.google_search import google_search

class SearchAgent:
    def __init__(self):
        pass

    def search_web(self, query: str):
        """Handles user search queries using Google Search."""
        results = google_search(query)

        if "error" in results[0]:
            return {"error": results[0]["error"]}

        formatted = "\n".join(
            [f"- {r['title']} ({r['link']})\n  {r['snippet']}" for r in results]
        )

        return {
            "answer": f"Here are the top results for your query: '{query}':\n{formatted}"
        }
