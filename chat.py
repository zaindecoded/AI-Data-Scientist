from __future__ import annotations

from typing import Any, Dict

from app.agents.base import BaseAgent


class ChatAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="chat", role="answer questions", description="Responds to user questions about the analysis.")

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        response = {"answer": "The analysis workflow is running and the system is ready for the next step."}
        state["chat"] = response
        return {"agent": self.name, "status": "completed", "message": "Chat response prepared.", "data": response}
