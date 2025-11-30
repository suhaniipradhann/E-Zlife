# SmartLife Planner — Multi-Agent Capstone (Concierge Track)

## Elevator pitch
SmartLife Planner is a voice-free, text-first multi-agent system that helps users turn a goal or request into a concrete, scheduled plan. It demonstrates Planner, Calendar, and Search agents, custom tools, session memory, context compaction, and basic observability.

## What I built
- PlannerAgent coordinates the workflow.
- CalendarAgent schedules tasks into time blocks.
- SearchAgent is a tool that optionally calls Google Custom Search (if API keys provided).
- InMemorySessionService holds immediate conversation history.
- Memory Bank persists simple long-term summaries.
- Observability via structured logging.

## How this meets the rubric
- **Multi-agent**: Planner + Calendar + Search (sequential agents).
- **Tools**: `tools/google_search.py` (custom tool); agents call tools via `SearchAgent`.
- **Sessions & Memory**: `memory.py` implements InMemorySessionService and a MemoryBank.
- **Context engineering**: session compaction patterns are shown in code comments and session summaries.
- **Observability**: logging across agents.
- **Deployment**: Can run locally or be deployed (instructions below).

## Run locally (quick)
1. Create a Python 3.11 venv:
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
