# agents/calendar_agent.py

class CalendarAgent:
    def __init__(self):
        self.events = []  # Store in memory for simplicity

    def add_event(self, title: str, date: str, time: str):
        event = {"title": title, "date": date, "time": time}
        self.events.append(event)
        return {"message": f"Event added: {title} on {date} at {time}"}

    def list_events(self):
        if not self.events:
            return {"events": "No events yet."}

        formatted = "\n".join(
            [f"- {e['title']} → {e['date']} {e['time']}" for e in self.events]
        )
        return {"events": formatted}
