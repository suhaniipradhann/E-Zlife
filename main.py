# main.py

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from agents.planner_agent import PlannerAgent
from agents.calendar_agent import CalendarAgent

app = FastAPI()

planner = PlannerAgent()
calendar = CalendarAgent()

class UserRequest(BaseModel):
    message: str

class CalendarAdd(BaseModel):
    title: str
    date: str
    time: str

# ---------- ROUTES ----------

@app.post("/chat")
def chat(request: UserRequest):
    """Main AI endpoint."""
    result = planner.plan(request.message)
    return result

@app.post("/calendar/add")
def add_event(event: CalendarAdd):
    return calendar.add_event(event.title, event.date, event.time)

@app.get("/calendar/list")
def show_events():
    return calendar.list_events()

@app.get("/")
def home():
    return {"status": "E-Zlife AI backend running!"}

# Run directly
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
