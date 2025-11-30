# utils/llm_call.py
import os
import openai

def get_api_key():
    return os.getenv("OPENAI_API_KEY") or os.getenv("GEMINI_API_KEY")

def call(prompt: str) -> str:
    key = get_api_key()
    if not key:
        # Fallback: return a simple template response
        return "1) Clarify goal\n2) Break into subtasks\n3) Estimate time\n4) Schedule\n5) Review"
    # Use OpenAI (works with OpenAI key). If you prefer Gemini, swap client call.
    openai.api_key = key
    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}],
        max_tokens=300
    )
    return resp.choices[0].message.content
