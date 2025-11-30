# agents/planner_agent.py

from agents.search_agent import SearchAgent

class PlannerAgent:
    def __init__(self):
        self.search_agent = SearchAgent()

    def plan(self, user_request: str):
        """
        Decides whether to search the web or respond directly.
        Simple routing logic.
        """

        search_keywords = ["search", "look up", "find", "google", "what is", "who is"]

        if any(k in user_request.lower() for k in search_keywords):
            query = user_request.replace("search", "").strip()
            return self.search_agent.search_web(query)

        return {
            "answer": f"Here’s my response to your request:\n{user_request}"
        }
