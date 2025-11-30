# memory.py
"""
Simple in-memory session + memory bank for demonstration.
SessionService holds session messages of immediate conversations.
MemoryBank holds long-term memory per user.
"""
import uuid
import logging
from typing import Dict, List

logger = logging.getLogger("Memory")

class InMemorySessionService:
    def __init__(self):
        self.sessions: Dict[str, List[dict]] = {}
        self.memories: Dict[str, List[dict]] = {}

    def create_session(self) -> str:
        sid = str(uuid.uuid4())
        self.sessions[sid] = []
        logger.info("Created session %s", sid)
        return sid

    def append_message(self, session_id: str, role: str, content):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append({"role": role, "content": content})
        logger.debug("Appended message to %s: %s", session_id, role)

    def get_session(self, session_id: str):
        return self.sessions.get(session_id, [])

    def add_memory(self, session_id: str, item):
        if session_id not in self.memories:
            self.memories[session_id] = []
        self.memories[session_id].append(item)
        logger.info("Added memory for %s", session_id)

    def get_memories(self, session_id: str):
        return self.memories.get(session_id, [])
